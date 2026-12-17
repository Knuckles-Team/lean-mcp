module

public section

@[expose] def triple (n : Nat) : Nat := n + n + n

theorem triple_eq (n : Nat) : triple n = n + n + n := rfl

end
