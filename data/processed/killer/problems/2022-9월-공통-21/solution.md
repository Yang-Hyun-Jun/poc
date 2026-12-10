21. 출제의도 : 지수함수와 로그함수의 그래프의 대칭성을 이용하여 삼각형의 넓이를 구할 수 있는가?

정답풀이 :
두 곡선 $y=a^{x-1}$, $y=\log_a(x-1)$ 사이의 관계를 먼저 살펴보자.
점 $(p,\ q)$가 곡선 $y=a^{x-1}$ 위에 있으면 $q=a^{p-1}$이므로
$p-1=\log_a q=\log_a\{(q+1)-1\}$
이다.
즉, 점 $(q+1,\ p-1)$은 곡선 $y=\log_a(x-1)$ 위에 있다.
이때 두 점 $(p,\ q)$, $(q+1,\ p-1)$은 직선 $y=x-1$에 대하여 대칭이므로 두 곡선은 직선 $y=x-1$에 대하여 대칭이다.

한편, 점 $(p,\ q)$가 직선 $y=-x+4$ 위에 있으면 $p+q=4$이고
$(q+1)+(p-1)=4$
이므로 점 $(q+1,\ p-1)$도 직선 $y=-x+4$ 위에 있다.
곡선 $y=a^{x-1}$은 증가하고 직선 $y=-x+4$는 감소하므로 두 그래프는 한 점에서만 만난다.
따라서 점 $\mathrm{B}$는 점 $\mathrm{A}$를 직선 $y=x-1$에 대하여 대칭이동한 점이다.

두 직선 $y=x-1$, $y=-x+4$의 교점을 $\mathrm{M}$이라 하면
$x-1=-x+4$에서 $x=\dfrac{5}{2}$이므로 $\mathrm{M}\left(\dfrac{5}{2},\ \dfrac{3}{2}\right)$
이고, 점 $\mathrm{M}$은 선분 $\mathrm{AB}$의 중점이다.
$\overline{\mathrm{AM}}=\sqrt{2}$이고 직선 $\mathrm{AB}$의 기울기가 $-1$이며 점 $\mathrm{A}$가 점 $\mathrm{M}$의 왼쪽 위에 있으므로
$\mathrm{A}\left(\dfrac{5}{2}-1,\ \dfrac{3}{2}+1\right)=\left(\dfrac{3}{2},\ \dfrac{5}{2}\right)$
$\mathrm{B}\left(\dfrac{5}{2}+1,\ \dfrac{3}{2}-1\right)=\left(\dfrac{7}{2},\ \dfrac{1}{2}\right)$
점 $\mathrm{A}$가 곡선 $y=a^{x-1}$ 위에 있으므로
$a^{\frac{1}{2}}=\dfrac{5}{2}$
$a=\dfrac{25}{4}$
이때 $\log_a\left(\dfrac{7}{2}-1\right)=\log_{\frac{25}{4}}\dfrac{5}{2}=\dfrac{1}{2}$이므로 점 $\mathrm{B}$도 곡선 $y=\log_a(x-1)$ 위에 있다.

점 $\mathrm{C}$의 좌표는 $\left(0,\ a^{-1}\right)=\left(0,\ \dfrac{4}{25}\right)$이다.
삼각형 $\mathrm{ABC}$의 넓이는 점 $\mathrm{C}$와 직선 $x+y-4=0$ 사이의 거리를 높이로 하여 구하자.
$\dfrac{\left|0+\dfrac{4}{25}-4\right|}{\sqrt{2}}=\dfrac{96}{25\sqrt{2}}$
이므로
$S=\dfrac{1}{2}\times 2\sqrt{2}\times \dfrac{96}{25\sqrt{2}}=\dfrac{96}{25}$
따라서
$50\times S=50\times \dfrac{96}{25}=192$

정답 192
