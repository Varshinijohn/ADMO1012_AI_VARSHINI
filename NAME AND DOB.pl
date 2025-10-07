% Simple Prolog Database with Name and Date of Birth

% Knowledge Base
person('Varshini', date(7, 10, 2002)).
person('Amala', date(15, 8, 2001)).
person('Ravi', date(25, 12, 2000)).
person('Priya', date(1, 1, 2003)).
person('Karthik', date(20, 5, 2002)).

% Rule to find DOB of a person
find_dob(Name, Date) :-
    person(Name, Date).

% Rule to find person(s) born on a specific date
find_person_by_dob(Date, Name) :-
    person(Name, Date).
