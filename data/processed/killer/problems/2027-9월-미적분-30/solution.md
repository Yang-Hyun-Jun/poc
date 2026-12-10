30. 출제의도 : 역함수의 정적분과 치환적분법을 이용하여 두 정적분의 합을 구할 수 있는가?

정답풀이 :
$f'(x)=2^{2x+\frac12\cos\pi x}\ln2\left(2-\frac\pi2\sin\pi x\right)>0$이므로 $f(x)$는 증가하여 역함수 $g(x)$가 존재한다.
$f(0)=2^{\frac12}$, $f(1)=2^{\frac32}$, $f(2)=2^{\frac92}$, $f(3)=2^{\frac{11}{2}}$이다.

첫째 적분은 $x=f(t)$로 치환하면 $g(x)=t$이고 $dx=f'(t)\,dt$이므로
$\int_{f(1)}^{f(3)}g(x)\,dx=\int_1^3tf'(t)\,dt$
부분적분법을 이용하면 $=\Big[tf(t)\Big]_1^3-\int_1^3f(t)\,dt=3f(3)-f(1)-\int_1^3f(t)\,dt$이다. ⋯⋯ ㉠
둘째 적분도 $x=f(u)$로 치환하면 $g(x)=u$이고 $g'(x)\,dx=du$이므로
$\int_{f(0)}^{f(2)}\frac{2^{4g(x)}g'(x)}{x}\,dx=\int_0^2\frac{2^{4u}}{f(u)}\,du=\int_0^22^{4u-2u-\frac12\cos\pi u}\,du=\int_0^22^{2u-\frac12\cos\pi u}\,du$이다.
$u=t-1$로 놓으면 $\cos\pi u=\cos(\pi t-\pi)=-\cos\pi t$이므로
$\int_0^22^{2u-\frac12\cos\pi u}\,du=\int_1^32^{2t-2+\frac12\cos\pi t}\,dt=\frac14\int_1^3f(t)\,dt$이다. ⋯⋯ ㉡

㉠에 $\frac14$을 곱한 것과 ㉡을 더하면 $\int_1^3f(t)\,dt$ 항이 서로 소거된다.
$\frac14\{3f(3)-f(1)\}=\frac14\left(3\times2^{\frac{11}{2}}-2^{\frac32}\right)=\frac14(96\sqrt2-2\sqrt2)=\frac{47}{2}\sqrt2$
$p$와 $q$는 서로소인 자연수이므로 $p=2$, $q=47$이다.
따라서 $p+q=49$

정답 49
