def alpha_beta(depth, idx, maximizing, values, alpha, beta):
    if depth == 3:
        return values[idx]
    if maximizing:
        best = float('-inf')
        for i in range(2):
            val = alpha_beta(depth + 1, idx * 2 + i, False, values, alpha, beta)
            best = max(best, val)
            alpha = max(alpha, best)
            if beta <= alpha:
                break
        return best
    else:
        best = float('inf')
        for i in range(2):
            val = alpha_beta(depth + 1, idx * 2 + i, True, values, alpha, beta)
            best = min(best, val)
            beta = min(beta, best)
            if beta <= alpha:
                break
        return best

# Example leaf values for a full binary tree of depth 3
values = [3, 5, 6, 9, 1, 2, 0, -1]
print("Optimal value:", alpha_beta(0, 0, True, values, float('-inf'), float('inf')))
