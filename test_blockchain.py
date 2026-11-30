from blockchain.transaction import Transaction
from blockchain.blockchain import Blockchain

bc = Blockchain()

tx = Transaction(

    "Alice",

    "Bob",

    100

)

block = bc.add_block(

    [tx.serialize().decode()]

)

print("=" * 50)

print("Height :", len(bc.chain))

print()

print("Hash")

print(block.hash[:80])

print()

print("Previous")

print(block.previous_hash)
