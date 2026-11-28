class Solution:
    def canAliceWin(self, n: int) -> bool:
        need = 10
        alice_turn = True

        while n >= need:
            n -= need
            need -= 1
            alice_turn = not alice_turn

        return not alice_turn