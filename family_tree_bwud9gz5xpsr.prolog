% База фактов о семье

% Предикаты: parent(Parent, Child), male(Person), female(Person)

% Определение родителей
parent(anna, bob).
parent(anna, carol).
parent(dave, bob).
parent(dave, carol).
parent(bob, emma).
parent(bob, frank).
parent(gina, emma).
parent(gina, frank).
parent(carol, hank).
parent(ivan, hank).

% Определение полов
male(dave).
male(bob).
male(frank).
male(hank).
male(ivan).

female(anna).
female(carol).
female(emma).
female(gina).