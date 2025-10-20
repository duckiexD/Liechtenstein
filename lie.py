def damerau_levenshtein_distance(s, t):
    m, n = len(s), len(t)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Инициализация
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    
    # Заполнение матрицы
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            cost = 0 if s[i - 1] == t[j - 1] else 1
            dp[i][j] = min(
                dp[i - 1][j] + 1,      # Удаление
                dp[i][j - 1] + 1,      # Вставка
                dp[i - 1][j - 1] + cost  # Замена
            )
            # Транспозиция
            if i > 1 and j > 1 and s[i - 1] == t[j - 2] and s[i - 2] == t[j - 1]:
                dp[i][j] = min(dp[i][j], dp[i - 2][j - 2] + 1)
    
    return dp[m][n]

# Примеры использования
print(damerau_levenshtein_distance("ca", "abc"))       # Вывод: 3
print(damerau_levenshtein_distance("kitten", "sitting"))  # Вывод: 3
print(damerau_levenshtein_distance("spam", "spma"))    # Вывод: 1