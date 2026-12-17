import Lean
open Lean Elab Term Meta

/-- The kind of a declaration this connector reports, or none. -/
def declKind (env : Environment) (n : Name) : ConstantInfo → Option String
  | .thmInfo _ => some "theorem"
  | .defnInfo _ => some (if Meta.isInstanceCore env n then "instance" else "definition")
  | .inductInfo _ => some (if isStructure env n then "structure" else "inductive")
  | _ => none

/-- Compiler-generated names are not declarations a person wrote. -/
def generated (n : Name) : Bool :=
  n.isInternal || match n with
    | .str _ s => s.startsWith "match_" || s.startsWith "proof_" || s.startsWith "eq_"
    | _ => false

/-- A declaration a person wrote has a source range; the recursors, `casesOn`, `noConfusion`,
`sizeOf_spec`, `ctorIdx`, `injEq` and similar companions that Lean derives from it have none.
The range table is read from the declaration's own module, so it needs no elaboration. -/
def written (env : Environment) (n : Name) : Bool :=
  (declRangeExt.find? env n).isSome

/-- Import `imports` with the environment extensions loaded, on every Lean version.
Newer Lean versions leave the extensions unloaded unless `importModules` is told to load them
(`loadExts`), and then `isInstance` and similar queries answer false; older versions always load
them and have no such parameter. The elaborator reads the signature of `importModules` and
chooses the call, so one source serves every installed toolchain. -/
elab "importEnv " imports:term : term => do
  let info ← getConstInfo ``Lean.importModules
  let hasLoadExts ← forallTelescope info.type fun xs _ => do
    for x in xs do
      if (← x.fvarId!.getUserName) == `loadExts then return true
    return false
  if hasLoadExts then
    elabTerm (← `(importModules (imports := $imports) (opts := {}) (trustLevel := 0) (loadExts := true))) none
  else
    elabTerm (← `(importModules (imports := $imports) (opts := {}) (trustLevel := 0))) none

/-- Print one JSON line per requested module and per declaration in those modules. -/
unsafe def main (args : List String) : IO UInt32 := do
  initSearchPath (← findSysroot)
  let wanted : NameSet := args.foldl (fun s a => s.insert a.toName) {}
  let imports := args.toArray.map fun a => ({ module := a.toName } : Import)
  enableInitializersExecution
  let env ← importEnv imports
  do
    let hdr := env.header
    for i in [0:hdr.moduleNames.size] do
      let m := hdr.moduleNames[i]!
      if wanted.contains m then
        let imps := hdr.moduleData[i]!.imports.map fun imp => Json.str imp.module.toString
        IO.println (Json.mkObj [("t", "module"), ("name", m.toString), ("imports", Json.arr imps)]).compress
    let inSet (n : Name) : Option Name :=
      match env.getModuleIdxFor? n with
      | some idx => let m := hdr.moduleNames[idx.toNat]!; if wanted.contains m then some m else none
      | none => none
    let all := env.constants.fold (fun acc n ci => acc.push (n, ci)) #[]
    for (n, ci) in all do
      if let some m := inSet n then
        if !generated n && written env n then
          if let some kind := declKind env n ci then
            let used := ci.type.getUsedConstants ++ (match ci.value? with | some v => v.getUsedConstants | none => #[])
            let deps := used.foldl (fun (s : NameSet) d =>
              if d != n && !generated d && written env d && (inSet d).isSome then s.insert d else s) {}
            let depJson := deps.toList.toArray.map fun d => Json.str d.toString
            IO.println (Json.mkObj [("t", "decl"), ("name", n.toString), ("kind", kind),
              ("module", m.toString), ("deps", Json.arr depJson)]).compress
    return 0
