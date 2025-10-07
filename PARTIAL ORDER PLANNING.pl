% --- Actions ---
action(pickup(X), [clear(X), ontable(X), handempty], [holding(X)]).
action(putdown(X), [holding(X)], [ontable(X), handempty]).
action(stack(X, Y), [holding(X), clear(Y)], [on(X, Y), handempty]).
action(unstack(X, Y), [on(X, Y), clear(X), handempty], [holding(X), clear(Y)]).

% --- POP Planner ---
plan(State, Goal, []) :- subset(Goal, State).
plan(State, Goal, [Action | Plan]) :-
    action(Action, Pre, Add),
    member(G, Goal),
    member(G, Add),
    plan(State, Pre, Plan).
