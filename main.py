"""Write THE APOLOGY SHOP poster text to /output/entry.txt."""

ENTRY = """THE APOLOGY SHOP
EST. THE NIGHT YOU DIDN'T CALL

We write the apology you've rehearsed in the shower for years.

For the mother you keep meaning to phone.
For the ex. The friend you ghosted. The boss you lied to.
For the child who heard the door slam.

PRICES
Postcard, short and honest ........ $6
One-page letter, no rambling ...... $18
Ten years late, read aloud first .. $40
Second draft after you cry ........ free

OPEN Tue-Sat, 4pm-midnight. Last customer 11:30.
One wooden table. Tea if your hands shake.
Last night's last customer left at 12:07, envelope in his coat.

HOUSE RULES
1. We write it. You deliver it by hand. Never by text.
2. No "if I hurt you." You did. Say how.
3. Bring facts, not excuses. Dates help. Blame doesn't.
4. Not to win them back. To tell the truth.

In the window, last week's sample:
"I was wrong about the money, and worse,
I let you find out alone."

Walk in with the story. Walk out with the words.
Sorry is not a message. It is a visit.
"""


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
