% База фактов Prolog о семье

% Мужчины
male(иван).
male(пётр).
male(андрей).
male(михаил).
male(алексей).

% Женщины
female(мария).
female(анна).
female(ольга).
female(екатерина).
female(дарья).

% Родительские отношения
parent(иван, пётр).
parent(иван, ольга).
parent(мария, пётр).
parent(мария, ольга).
parent(пётр, алексей).
parent(пётр, дарья).
parent(анна, алексей).
parent(анна, дарья).
parent(андрей, екатерина).
parent(ольга, екатерина).

% Предикаты для определения отца и матери
father(Father, Child) :- male(Father), parent(Father, Child).
mother(Mother, Child) :- female(Mother), parent(Mother, Child).

% Предикат для определения ребенка
child(Child, Parent) :- parent(Parent, Child).

% Предикат для определения братьев и сестер
sibling(X, Y) :- parent(Z, X), parent(Z, Y), X \= Y.

% Предикат для определения брата
brother(Brother, Sibling) :- male(Brother), sibling(Brother, Sibling).

% Предикат для определения сестры
sister(Sister, Sibling) :- female(Sister), sibling(Sister, Sibling).

% Предикат для определения дедушки
grandfather(Grandfather, Grandchild) :- male(Grandfather), parent(Grandfather, X), parent(X, Grandchild).

% Предикат для определения бабушки
grandmother(Grandmother, Grandchild) :- female(Grandmother), parent(Grandmother, X), parent(X, Grandchild).