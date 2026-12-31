from chain import *

# --- Challenge 1: Add block 3 with two transactions and validate ---
txs_block_3 = [
    tx("Meena", "Asha", 10),
    tx("Ravi", "Meena", 15)
]
chain.append(mine(3, txs_block_3, chain[-1]["hash"]))
print("Challenge 1:", validate(chain))
show(chain)

# --- Challenge 2: Delete block 1 and explain the message ---
broken_chain = list(chain)  # make a copy so we don't break Challenge 3
del broken_chain[1]
print("\nChallenge 2:", validate(broken_chain))

# --- Challenge 3 (Stretch): Reject transactions spending more than sender has ---
def validate_with_funds(c):
    bal = {}
    for i, b in enumerate(c):
        if b["hash"] != block_hash(b):
            return f"Block {i} INVALID: contents do not match hash"
        if not b["hash"].startswith("0" * DIFFICULTY):
            return f"Block {i} INVALID: no proof of work"
        if i > 0 and b["prev_hash"] != c[i-1]["hash"]:
            return f"Block {i} INVALID: broken link to block {i-1}"

        # Replay transactions in order and check running balances
        for t in b["transactions"]:
            sender = t["from"]
            receiver = t["to"]
            amount = t["amount"]
            if sender != "SYSTEM":
                if bal.get(sender, 0) < amount:
                    return f"Block {i} INVALID: {sender} overspent ({amount} > {bal.get(sender, 0)})"
                bal[sender] -= amount
            bal[receiver] = bal.get(receiver, 0) + amount

    return "Chain is VALID (with funds verified)"

# Test Challenge 3 by adding an invalid overspending block
bad_chain = list(chain)
bad_chain.append(mine(4, [tx("Meena", "Asha", 9999)], bad_chain[-1]["hash"]))
print("\nChallenge 3 (Valid chain):", validate_with_funds(chain))
print("Challenge 3 (Overspend test):", validate_with_funds(bad_chain))