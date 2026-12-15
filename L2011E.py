# Final Value of Variable After Performing Operations
class Solution:
    def finalValueAfterOperations(self, operations: list[str]) -> int:
        x = 0
        for op in operations:
            if op.upper() == '++X' or op.upper() == 'X++':
                x += 1
            elif op.upper() == '--X' or op.upper() == 'X--':
                x -= 1
            else: continue
        return x
