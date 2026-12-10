28. 출제의도 : 역함수의 정적분과 접선의 방정식을 이용하여 정적분의 값을 구할 수 있는가?

정답풀이 :
$f'(x)=x-1+\dfrac{1}{1+x}=\dfrac{x^2}{1+x}$ (단, $x>-1$)
곡선 $y=f(x)$ 위의 점 $(s,\ f(s))$에서의 접선의 방정식은
$y=f'(s)(x-s)+f(s)$
이므로 이 접선이 $y$축과 만나는 점은 $(0,\ f(s)-sf'(s))$이다.
점 $(s,\ f(s))$에서 $y$축에 내린 수선의 발은 $(0,\ f(s))$이므로 두 점 사이의 거리는
$|sf'(s)|=\dfrac{s^3}{1+s}$ $(s>0)$
이다.
$h(s)=\dfrac{s^3}{1+s}$ $(s>0)$이라 하면
$h'(s)=\dfrac{3s^2(1+s)-s^3}{(1+s)^2}=\dfrac{2s^3+3s^2}{(1+s)^2}>0$
이므로 $h(s)$는 $s>0$에서 증가하고, 양수 $t$에 대하여 $h(s)=t$인 $s$가 하나로 정해진다.
즉, $g(t)$는 함수 $h(s)$의 역함수이다.

적분 구간의 양 끝에 대응하는 $s$의 값을 구하자.
$h(1)=\dfrac12$, $h(3)=\dfrac{27}{4}$이므로 $g\left(\dfrac12\right)=1$, $g\left(\dfrac{27}{4}\right)=3$이다.
$t=h(s)$로 치환하면 $dt=h'(s)\,ds$이고 $g(t)=s$이므로
$\displaystyle\int_{\frac12}^{\frac{27}{4}}g(t)\,dt=\int_1^3 s\,h'(s)\,ds$
부분적분법에 의하여
$\displaystyle\int_1^3 s\,h'(s)\,ds=\Big[s\,h(s)\Big]_1^3-\int_1^3h(s)\,ds$
$\displaystyle\qquad\qquad\quad\ =3\times\frac{27}{4}-1\times\frac12-\int_1^3\frac{s^3}{1+s}\,ds$
이때 $\dfrac{s^3}{1+s}=s^2-s+1-\dfrac{1}{1+s}$이므로
$\displaystyle\int_1^3\frac{s^3}{1+s}\,ds=\left[\frac{s^3}{3}-\frac{s^2}{2}+s-\ln(1+s)\right]_1^3$
$\qquad\qquad\qquad\ =\left(\dfrac{15}{2}-\ln4\right)-\left(\dfrac56-\ln2\right)=\dfrac{20}{3}-\ln2$
따라서
$\displaystyle\int_{\frac12}^{\frac{27}{4}}g(t)\,dt=\frac{81}{4}-\frac12-\frac{20}{3}+\ln2=\frac{157}{12}+\ln2$

정답 ⑤
