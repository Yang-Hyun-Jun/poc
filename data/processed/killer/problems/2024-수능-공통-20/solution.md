20. 출제의도 : 접선의 방정식과 두 직선이 수직일 조건을 이용하여 선분의 길이의 곱을 구할 수 있는가?

정답풀이 :
$f(x)=-x^3+ax^2+2x$에서
$f'(x)=-3x^2+2ax+2$
이다.

$f'(0)=2$이므로 점 $\mathrm{O}$에서의 접선의 방정식은 $y=2x$이다.
점 $\mathrm{A}$의 좌표를 구하기 위해 $-x^3+ax^2+2x=2x$를 풀면
$x^2(x-a)=0$
이므로 $x=a$이다.
즉, $\mathrm{A}(a, 2a)$이다.

$f'(a)=-3a^2+2a^2+2=2-a^2$이고 $a>\sqrt{2}$이므로 $f'(a)<0$이다.
점 $\mathrm{A}$에서의 접선의 방정식은
$y=(2-a^2)(x-a)+2a$
이고, $y=0$을 대입하면 점 $\mathrm{B}$의 $x$좌표는
$$x=a-\frac{2a}{2-a^2}=a+\frac{2a}{a^2-2}$$
이다.

점 $\mathrm{A}$가 선분 $\mathrm{OB}$를 지름으로 하는 원 위에 있으려면 $\angle\mathrm{OAB}=90^\circ$, 즉 두 직선 $\mathrm{OA}$와 $\mathrm{AB}$가 서로 수직이어야 한다.
직선 $\mathrm{OA}$의 기울기는 $2$, 직선 $\mathrm{AB}$의 기울기는 $2-a^2$이므로
$2(2-a^2)=-1$
에서 $a^2=\dfrac{5}{2}$이다.
이는 $a>\sqrt{2}$를 만족시킨다.

이때 $a^2-2=\dfrac{1}{2}$이므로 점 $\mathrm{B}$의 $x$좌표는 $a+4a=5a$이고, $\mathrm{B}(5a, 0)$이다.
$$\overline{\mathrm{OA}}=\sqrt{a^2+(2a)^2}=\sqrt{5}\,a$$
$$\overline{\mathrm{AB}}=\sqrt{(5a-a)^2+(0-2a)^2}=2\sqrt{5}\,a$$
따라서
$$\overline{\mathrm{OA}}\times\overline{\mathrm{AB}}=10a^2=10\times\frac{5}{2}=25$$

정답 25
