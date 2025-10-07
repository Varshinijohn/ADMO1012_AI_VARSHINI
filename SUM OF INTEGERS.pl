% Program to find the sum of integers from 1 to N

% Base case: sum of numbers up to 0 is 0
sum(0, 0).

% Recursive case: sum(N) = N + sum(N-1)
sum(N, Result) :-
    N > 0,
    N1 is N - 1,
    sum(N1, Temp),
    Result is N + Temp.
