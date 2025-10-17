% 定义父母关系 (parent/2)
parent(tom, bob).
parent(tom, liz).
parent(bob, ann).
parent(bob, pat).
parent(pat, jim).

% 定义祖父母关系 (grandparent/2)
% X是Z的祖父母，如果X是Y的父母，且Y是Z的父母
grandparent(X, Z) :-
    parent(X, Y),
    parent(Y, Z).

% 定义孙子/孙女关系 (grandchild/2)
% Z是X的孙子/孙女，如果X是Z的祖父母
grandchild(Z, X) :-
    grandparent(X, Z).

% 定义祖先关系 (ancestor/2) - 递归定义
% X是Z的祖先，如果X是Z的直接父母
ancestor(X, Z) :-
    parent(X, Z).
% 或者如果X是Y的父母，且Y是Z的祖先
ancestor(X, Z) :-
    parent(X, Y),
    ancestor(Y, Z).

% 定义后代关系 (descendant/2)
% Z是X的后代，如果X是Z的祖先
descendant(Z, X) :-
    ancestor(X, Z).