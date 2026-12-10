14. 출제의도 : 탄젠트함수의 주기와 그래프의 대칭성을 이용하여 조건을 만족시키는 상수의 값을 구할 수 있는가?

정답풀이 :
함수 $f(x)=\tan\frac{x}{k}$의 주기는 $\frac{\pi}{\frac{1}{k}}=k\pi$이다.
점 A의 $x$좌표를 $a$ $\left(0<a<\frac{k\pi}{2}\right)$라 하면 $f(a)=p$이고,
주기가 $k\pi$이므로 $f(a+k\pi)=f(a)=p$이다.
따라서 점 B의 $x$좌표는 $a+k\pi$이고
$\overline{\mathrm{PA}}=a$, $\overline{\mathrm{AB}}=k\pi$
$\overline{\mathrm{AB}}=3\overline{\mathrm{PA}}$에서 $k\pi=3a$, 즉 $a=\frac{k\pi}{3}$이다.
그러므로
$p=f\left(\frac{k\pi}{3}\right)=\tan\frac{\pi}{3}=\sqrt{3}$

점 C의 좌표를 구하자.
$0<x<\frac{k\pi}{2}$에서 $f(x)>0$이므로 점 C는 $\frac{k\pi}{2}<x<\frac{3k\pi}{2}$에 있다.
$\tan\frac{x}{k}=-\sqrt{3}$이고 $\frac{\pi}{2}<\frac{x}{k}<\frac{3\pi}{2}$이므로 $\frac{x}{k}=\frac{2\pi}{3}$, 즉 $x=\frac{2k\pi}{3}$이다.
따라서
$\mathrm{B}\left(\frac{4k\pi}{3},\ \sqrt{3}\right)$, $\mathrm{C}\left(\frac{2k\pi}{3},\ -\sqrt{3}\right)$
선분 BC의 중점의 좌표는 $(k\pi,\ 0)$이므로 선분 BC는 $x$축 위의 점 $\mathrm{D}(k\pi,\ 0)$을 지난다.
[그림: $y=\tan\frac{x}{k}$의 그래프에서 두 번째 가지가 $x$축과 만나는 점 D$(k\pi, 0)$을 선분 BC가 지나고, 삼각형 OCB를 선분 OD로 두 삼각형 ODB, ODC로 나눈 그림]
삼각형 OCB를 선분 OD로 나누면 두 삼각형 ODB, ODC의 밑변은 $\overline{\mathrm{OD}}=k\pi$, 높이는 모두 $\sqrt{3}$이므로
(삼각형 OCB의 넓이)$=\frac{1}{2}\times k\pi\times\sqrt{3}+\frac{1}{2}\times k\pi\times\sqrt{3}$
$\qquad\qquad\qquad\quad=\sqrt{3}k\pi$
$\sqrt{3}k\pi=\frac{5\pi}{3}$에서
$k=\frac{5}{3\sqrt{3}}=\frac{5\sqrt{3}}{9}$
이때 $k>0$, $p=\sqrt{3}>0$이므로 조건을 만족시킨다.
따라서
$k+p=\frac{5\sqrt{3}}{9}+\sqrt{3}=\frac{14\sqrt{3}}{9}$

정답 ③
