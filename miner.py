import hashlib
import random


def mine_block(previous_hash, data, difficulty):
    """Simuluje těžení bloku, dokud nenajde platný hash."""

    nonce = 0
    target_prefix = '0' * difficulty
    print(f"  Těžím blok... (obtížnost {difficulty}, cíl '{target_prefix}...')")

    while True:
        text_to_hash = f"{data}{previous_hash}{nonce}"
        hash_result = hashlib.sha256(text_to_hash.encode()).hexdigest()

        if hash_result.startswith(target_prefix):
            print(f"  BLOK VYTĚŽEN! (Nonce: {nonce})")
            return hash_result, nonce

        nonce += 1


if __name__ == "__main__":

    difficulties = [2, 3, 4, 5, 6]
    previous_block_hash = "-"
    blockchain_file_content = []

    print("--- ZAHÁJENÍ SIMULACE TĚŽENÍ (PoW) ---")

    for height, diff in enumerate(difficulties):
        print(f"\n[BLOK {height}]")

        # Vygenerování a hashování náhodných dat
        data_raw = str(random.randint(1000, 999999))
        data_hash = hashlib.sha256(data_raw.encode()).hexdigest()

        # Spuštění těžení
        (new_block_hash, nonce) = mine_block(previous_block_hash, data_raw, diff)

        # Sestavení textového výstupu
        block_output = f"""Výška bloku: {height}
        Hash bloku: {new_block_hash}
        Hash předchozího: {previous_block_hash}
        Data: {data_hash} -> Hash(Data RAW)
        Data RAW: {data_raw} -> (Random číslo)
        Nonce: {nonce}
        Obtížnost: {diff}"""

        blockchain_file_content.append(block_output)

        # Hash bloku se stává "předchozím" hashem pro další kolo
        previous_block_hash = new_block_hash

    print("\n--- SIMULACE DOKONČENA ---")

    # Zápis do souboru
    try:
        with open("blockchain.txt", "w", encoding="utf-8") as f:
            f.write("\n\n".join(blockchain_file_content))
        print(f"Výsledky zapsány do souboru: blockchain.txt")
    except IOError as e:
        print(f"Chyba při zápisu do souboru: {e}")
