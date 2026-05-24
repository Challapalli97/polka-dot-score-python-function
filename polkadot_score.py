"""
Angelica Polka Dot Challenge
-----------------------------
Computes the polka dot score from the ASCII art of Angelica.

Formula:
    score = num_polkadots_outside_lips_range
            + (num_polkadots_inside_lips_range) * num_pupil_chars

Key observations from the art:
  - Polkadots  : 'O' characters on the dress
  - Lips       : "('''''' ®'''''''')" — the ( and ) delimiters.
                 All positions are compared in UTF-8 BYTE offsets because
                 the ® in the lips line is a 2-byte character, shifting the
                 closing ')' to byte position 31 (not char position 30).
  - Pupils     : the two '•' chars in "• ; •" on the face line.
                 The hint says no ', `, or - chars are in the pupils,
                 so each pupil is a single '•'. Both together = 2 chars.

Correct score for the reference art: 20 + 21 * 2 = 62
"""


def computePolkadotScore(ascii_art: str) -> int:
    """
    Returns the polka dot score for the given Angelica ASCII art string.

    Parameters
    ----------
    ascii_art : str
        The full ASCII art string (multi-line).

    Returns
    -------
    int
        The computed polka dot score using:
          outside_count + inside_count * num_pupil_chars

    Notes
    -----
    X-coordinates are measured as UTF-8 byte offsets within each line,
    not Python character indices. This matters because multi-byte Unicode
    characters (e.g. ® U+00AE, ¬ U+00AC) shift byte positions relative
    to character positions.
    """
    lines = ascii_art.split("\n")

    # ------------------------------------------------------------------
    # 1. Locate the lips and record their byte-offset x-coordinates.
    #    The lips line contains "('''''' ®'''''''')".
    #    The hint says no ', `, or - chars appear in lips/pupils,
    #    so the lips are delimited by ( and ).
    #    We encode each line to bytes to get true byte positions.
    # ------------------------------------------------------------------
    lips_start_x = None
    lips_end_x = None

    for line in lines:
        if "('''''''" in line or "('''" in line:
            line_bytes = line.encode("utf-8")
            lips_start_x = line_bytes.index(b"(")
            lips_end_x = line_bytes.index(b")", lips_start_x + 1)
            break

    if lips_start_x is None or lips_end_x is None:
        raise ValueError("Could not locate Angelica's lips in the ASCII art.")

    # ------------------------------------------------------------------
    # 2. Count the characters used to represent BOTH pupils.
    #    The pupils appear as "• ; •" in the face area.
    #    The hint says no ', `, or - chars are in the pupils,
    #    so each pupil is represented by a single '•' (U+2022).
    #    We find the first line that has '•', has ';', and has no 'O'.
    # ------------------------------------------------------------------
    num_pupil_chars = None

    for line in lines:
        if "\u2022" in line and ";" in line and "O" not in line:
            num_pupil_chars = line.count("\u2022")
            break

    if num_pupil_chars is None:
        raise ValueError("Could not locate Angelica's pupils in the ASCII art.")

    # ------------------------------------------------------------------
    # 3. Count polkadots ('O') using byte-offset x-coordinates.
    #    For each line, walk character by character while tracking the
    #    running byte offset. When an 'O' is found, compare its byte
    #    offset against the lips range [lips_start_x, lips_end_x].
    # ------------------------------------------------------------------
    inside_count = 0
    outside_count = 0

    for line in lines:
        byte_pos = 0
        for ch in line:
            if ch == "O":
                if lips_start_x <= byte_pos <= lips_end_x:
                    inside_count += 1
                else:
                    outside_count += 1
            byte_pos += len(ch.encode("utf-8"))

    # ------------------------------------------------------------------
    # 4. Apply the scoring formula.
    # ------------------------------------------------------------------
    return outside_count + inside_count * num_pupil_chars


# ---------------------------------------------------------------------------
# Quick self-test when run directly
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    import os

    art_path = os.path.join(os.path.dirname(__file__), "angelica.txt")
    if os.path.exists(art_path):
        with open(art_path) as f:
            art = f.read()
        score = computePolkadotScore(art)
        print(f"Polka dot score: {score}")
    else:
        print("Place the Angelica ASCII art in 'angelica.txt' next to this file.")
        print("Expected score for the reference art: 62")
