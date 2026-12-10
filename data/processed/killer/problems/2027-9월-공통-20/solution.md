20. 출제의도 : 삼각함수의 그래프의 대칭성과 주기를 이용하여 교점의 좌표를 나타내고 삼각형의 넓이의 비를 이용하여 빈칸에 알맞은 식과 값을 구할 수 있는가?

정답풀이 :
점 A는 제1사분면 위의 점이므로 $\sin a>0$ 이고 $-k\cos a>0$ 에서 $\cos a<0$ 이다.
따라서 $\dfrac{\pi}{2}<a<\pi$ 이고, $\sin a=-k\cos a$ 에서 $\tan a=-k$ 이다.

먼저 점 B의 $x$좌표를 구하자.
두 곡선이 만나는 점의 $x$좌표는 $\tan x=-k$ 를 만족시키고, 함수 $y=\tan x$의 주기는 $\pi$ 이다.
$\tan(a+\pi)=\tan a=-k$ 이고 $\dfrac{3\pi}{2}<a+\pi<2\pi$ 이므로 $x=a+\pi$ 인 점은 제4사분면 위에 있다.
이때 $f(a+\pi)=\sin(a+\pi)=-\sin a$ 이므로
$$\mathrm{B}\left(\boxed{a+\pi},\ -\sin a\right)$$
이다.

다음으로 점 D의 $x$좌표를 구하자.
$\cos(2\pi-x)=\cos x$ 이므로 곡선 $y=g(x)$는 직선 $x=\pi$에 대하여 대칭이다.
따라서 직선 $y=-\sin a$ 위의 점 B와 대칭인 점이 D이고, 그 $x$좌표는 $2\pi-(a+\pi)=\pi-a$ 이다.
$$\mathrm{D}\left(\boxed{\pi-a},\ -\sin a\right)$$
같은 방법으로 점 C의 $x$좌표는 $2\pi-a$ 이고 $\mathrm{C}(2\pi-a,\ \sin a)$ 이다.

이제 두 삼각형의 넓이를 $a$로 나타내자.
$\overline{\mathrm{DB}}=(a+\pi)-(\pi-a)=2a$ 이고, 점 C와 직선 DB 사이의 거리는 $\sin a-(-\sin a)=2\sin a$ 이므로
$$(\text{삼각형 CDB의 넓이})=\frac{1}{2}\times 2a\times 2\sin a=2a\sin a$$
삼각형 AOD는 선분 AD가 $x$축과 만나는 점을 기준으로 두 삼각형으로 나눌 수 있다.
두 점 $\mathrm{A}(a,\ \sin a)$, $\mathrm{D}(\pi-a,\ -\sin a)$ 의 $y$좌표가 서로 부호만 다르므로 선분 AD의 중점 $\left(\dfrac{\pi}{2},\ 0\right)$ 이 $x$축 위에 있다.
이 점을 M이라 하면 $\overline{\mathrm{OM}}=\dfrac{\pi}{2}$ 이므로
$$(\text{삼각형 AOD의 넓이})=\frac{1}{2}\times\frac{\pi}{2}\times\sin a+\frac{1}{2}\times\frac{\pi}{2}\times\sin a=\frac{\pi}{2}\sin a$$
$(\text{삼각형 AOD의 넓이})=\dfrac{5}{14}\times(\text{삼각형 CDB의 넓이})$ 에서
$$\frac{\pi}{2}\sin a=\frac{5}{14}\times 2a\sin a$$
$\sin a>0$ 이므로
$$a=\frac{7}{10}\pi$$
이고, 이는 $\dfrac{\pi}{2}<a<\pi$ 를 만족시킨다.
따라서 $a=\boxed{\dfrac{7}{10}\pi}$ 이고 $k=-\tan\dfrac{7}{10}\pi=\tan\dfrac{3}{10}\pi>\tan\dfrac{\pi}{4}=1$ 이므로 $k>1$ 도 만족시킨다.

이상에서 $p(a)=a+\pi$, $q(a)=\pi-a$, $\alpha=\dfrac{7}{10}\pi$ 이므로
$$3\times\frac{p(\alpha)}{q(\alpha)}=3\times\frac{\frac{17}{10}\pi}{\frac{3}{10}\pi}=17$$

정답 17
