22. 출제의도 : 지수함수와 로그함수의 그래프의 대칭성과 평행이동을 이용하여 직사각형의 꼭짓점이 만족시키는 조건을 해결할 수 있는가?

정답풀이 :
먼저 주어진 네 곡선 사이의 관계를 살펴보자.
곡선 $y=2x^2-\frac{7}{2}x+3$을 $x$축의 방향으로 $1$만큼, $y$축의 방향으로 $-1$만큼 평행이동하면
$y=2(x-1)^2-\frac{7}{2}(x-1)+3-1=2x^2-\frac{15}{2}x+\frac{15}{2}$
이므로 조건 (나)의 이차함수의 그래프는 조건 (가)의 이차함수의 그래프를 $x$축의 방향으로 $1$만큼, $y$축의 방향으로 $-1$만큼 평행이동한 것이다.
또 곡선 $y=a^x$ 위의 점 $(s,\ a^s)$를 직선 $y=x-\frac{1}{4}$에 대하여 대칭이동한 점은 $\left(a^s+\frac{1}{4},\ s-\frac{1}{4}\right)$이고, 이 점은
$y=\log_a\left(x-\frac{1}{4}\right)-\frac{1}{4}$
위에 있다.
즉, 두 곡선 $y=a^x$, $y=\log_a\left(x-\frac{1}{4}\right)-\frac{1}{4}$은 직선 $y=x-\frac{1}{4}$에 대하여 대칭이다.

직사각형 $\mathrm{ABCD}$에서 두 선분 $\mathrm{AD}$, $\mathrm{BC}$는 평행하고 길이가 같으므로 두 점 $\mathrm{D}$, $\mathrm{C}$는 두 점 $\mathrm{A}$, $\mathrm{B}$를 같은 방향으로 같은 거리만큼 평행이동한 점이다.
이 평행이동이 $x$축의 방향으로 $1+m$만큼, $y$축의 방향으로 $-1+l$만큼의 평행이동이라 하자.
두 점 $\mathrm{C}$, $\mathrm{D}$를 $x$축의 방향으로 $-1$만큼, $y$축의 방향으로 $1$만큼 평행이동한 점을 각각 $\mathrm{C'}$, $\mathrm{D'}$이라 하면, 네 점 $\mathrm{A}$, $\mathrm{B}$, $\mathrm{C'}$, $\mathrm{D'}$은 모두 곡선 $y=2x^2-\frac{7}{2}x+3$ 위에 있고, $\mathrm{D'}$, $\mathrm{C'}$은 $\mathrm{A}$, $\mathrm{B}$를 $x$축의 방향으로 $m$만큼, $y$축의 방향으로 $l$만큼 평행이동한 점이다.
이 곡선 위의 두 점의 $x$좌표가 $x_1$, $x_2$일 때 두 점을 지나는 직선의 기울기는
$\frac{2(x_2^2-x_1^2)-\frac{7}{2}(x_2-x_1)}{x_2-x_1}=2(x_1+x_2)-\frac{7}{2}$
이다.
직선 $\mathrm{AB}$와 직선 $\mathrm{D'C'}$은 평행하므로 기울기가 같아야 하고, 두 점 $\mathrm{A}$, $\mathrm{B}$의 $x$좌표를 $\alpha$, $\beta$라 하면
$2(\alpha+\beta)-\frac{7}{2}=2(\alpha+\beta+2m)-\frac{7}{2}$
에서 $m=0$이다.
그런데 곡선 $y=2x^2-\frac{7}{2}x+3$ 위의 점을 $y$축의 방향으로만 평행이동한 점이 다시 이 곡선 위에 있으려면 $l=0$이어야 한다.
따라서 $\mathrm{D}$, $\mathrm{C}$는 각각 $\mathrm{A}$, $\mathrm{B}$를 $x$축의 방향으로 $1$만큼, $y$축의 방향으로 $-1$만큼 평행이동한 점이다.

이때 직선 $\mathrm{AD}$의 기울기는 $-1$이고 직선 $\mathrm{AB}$는 직선 $\mathrm{AD}$와 수직이어야 하므로 직선 $\mathrm{AB}$의 기울기는 $1$이다.
직선 $\mathrm{AB}$의 방정식을 $y=x+c$라 하고, $\mathrm{A}(s,\ s+c)$, $\mathrm{B}(u,\ u+c)$ $(s\ne u)$라 하자.
두 점이 곡선 $y=a^x$ 위에 있으므로
$a^s=s+c,\quad a^u=u+c$ ⋯⋯ ㉠
점 $\mathrm{D}(s+1,\ s+c-1)$이 곡선 $y=\log_a\left(x-\frac{1}{4}\right)-\frac{1}{4}$ 위에 있으려면
$s+c-1=\log_a\left(s+\frac{3}{4}\right)-\frac{1}{4}$
즉, $a^{s+c-\frac{3}{4}}=s+\frac{3}{4}$
이어야 한다.
㉠에 의하여 $a^{s+c-\frac{3}{4}}=a^s\times a^{c-\frac{3}{4}}=(s+c)\,a^{c-\frac{3}{4}}$이므로 $k=a^{c-\frac{3}{4}}$이라 하면
$(s+c)k=s+\frac{3}{4}$
같은 방법으로 점 $\mathrm{C}$에 대하여
$(u+c)k=u+\frac{3}{4}$
두 식을 빼면 $(s-u)k=s-u$이고 $s\ne u$이므로 $k=1$이다.
$a>1$이므로 $c-\frac{3}{4}=0$, 즉 $c=\frac{3}{4}$
따라서 두 점 $\mathrm{A}$, $\mathrm{B}$는 직선 $y=x+\frac{3}{4}$과 곡선 $y=2x^2-\frac{7}{2}x+3$의 교점이다.
$2x^2-\frac{7}{2}x+3=x+\frac{3}{4}$에서
$8x^2-18x+9=0$
$(4x-3)(2x-3)=0$
$x=\frac{3}{4}$ 또는 $x=\frac{3}{2}$
이므로 두 점의 좌표는 $\left(\frac{3}{4},\ \frac{3}{2}\right)$, $\left(\frac{3}{2},\ \frac{9}{4}\right)$이다.
두 점이 곡선 $y=a^x$ 위에 있으므로
$a^{\frac{3}{4}}=\frac{3}{2}$, $a^{\frac{3}{2}}=\frac{9}{4}$
이고 두 식은 서로 모순되지 않는다.
이때 $\mathrm{D}\left(\frac{7}{4},\ \frac{1}{2}\right)$에 대하여 $\log_a\frac{3}{2}-\frac{1}{4}=\frac{3}{4}-\frac{1}{4}=\frac{1}{2}$, $\mathrm{C}\left(\frac{5}{2},\ \frac{5}{4}\right)$에 대하여 $\log_a\frac{9}{4}-\frac{1}{4}=\frac{3}{2}-\frac{1}{4}=\frac{5}{4}$이므로 조건 (나)를 만족시킨다.
$a^{\frac{3}{4}}=\frac{3}{2}$에서
$a^3=\left(\frac{3}{2}\right)^4=\frac{81}{16}$
따라서 $p=16$, $q=81$이므로
$p+q=97$

정답 97
