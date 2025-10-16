% Prolog rules for grandparent-grandchild relationship

% Define parent relationship (example facts)
parent(john, mary).
parent(john, steve).
parent(mary, lisa).
parent(mary, paul).
parent(steve, emma).

% Define grandparent relationship
% X is a grandparent of Z if X is a parent of Y and Y is a parent of Z
grandparent(X, Z) :- parent(X, Y), parent(Y, Z).

% Query examples:
% To find all grandparents: ?- grandparent(X, Y).
% To check if someone is a grandparent of someone else: ?- grandparent(john, lisa).