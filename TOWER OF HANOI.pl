% Towers of Hanoi in Prolog

% Base case: Move one disk directly from Source to Destination
move(1, Source, Destination, _) :-
    format('Move disk from ~w to ~w~n', [Source, Destination]).

% Recursive case: Move N disks from Source to Destination using Auxiliary
move(N, Source, Destination, Auxiliary) :-
    N > 1,
    M is N - 1,
    move(M, Source, Auxiliary, Destination),
    move(1, Source, Destination, Auxiliary),
    move(M, Auxiliary, Destination, Source).
