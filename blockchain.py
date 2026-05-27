import hashlib
import datetime

class Blockchain:

    def __init__(self):
        self.chain = []
        self.create_genesis_block()

    def create_genesis_block(self):
        block = {
            "index": 0,
            "timestamp": str(datetime.datetime.now()),
            "record_id": 0,
            "hash": "0",
            "previous_hash": "0"
        }
        self.chain.append(block)

    def add_block(self, record_id, hash_value):
        previous_block = self.chain[-1]
        block = {
            "index": len(self.chain),
            "timestamp": str(datetime.datetime.now()),
            "record_id": record_id,
            "hash": hash_value,
            "previous_hash": previous_block["hash"]
        }
        self.chain.append(block)

    def get_hash(self, record_id):
        for block in self.chain:
            if block["record_id"] == record_id:
                return block["hash"]
        return None