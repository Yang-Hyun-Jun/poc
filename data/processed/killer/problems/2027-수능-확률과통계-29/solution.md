29. 출제의도 : 이산확률변수의 평균, 분산, 표준편차의 관계를 이용하여 조건을 만족시키는 값의 최댓값을 구할 수 있는가?

정답풀이 :
확률의 합이 1이므로
$2a^2+2b+2a=1$, 즉 $b=\dfrac{1-2a-2a^2}{2}$ ⋯⋯ ㉠
이다.
또 각 확률은 0 이상이므로 $a\ge0$, $b\ge0$이어야 하고, $b\ge0$에서
$2a^2+2a\le1$ ⋯⋯ ㉡
이다.

확률분포가 $X=0$에 대하여 대칭이므로
$$\mathrm{E}(X)=-3ka^2-2kb-ka+ka+2kb+3ka^2=0$$
이다.
따라서
$$\begin{aligned}\mathrm{V}(X)&=\mathrm{E}(X^2)-\{\mathrm{E}(X)\}^2\\&=2\times9k^2a^2+2\times4k^2b+2\times k^2a\\&=k^2(18a^2+8b+2a)\end{aligned}$$
이다.
㉠에서 $8b=4-8a-8a^2$이므로
$$\mathrm{V}(X)=k^2(10a^2-6a+4)$$
이다.

이제 $1\le\mathrm{V}(X)\le\sigma(X)$를 $\mathrm{V}(X)$에 대한 조건으로 바꾸자.
$\sigma(X)=\sqrt{\mathrm{V}(X)}$이고 $\mathrm{V}(X)\ge1>0$이므로 $\mathrm{V}(X)\le\sqrt{\mathrm{V}(X)}$의 양변을 $\sqrt{\mathrm{V}(X)}$로 나누면 $\sqrt{\mathrm{V}(X)}\le1$, 즉 $\mathrm{V}(X)\le1$이다.
따라서 주어진 조건이 성립하려면 $\mathrm{V}(X)=1$이어야 하므로
$$k^2=\frac{1}{10a^2-6a+4}$$
이다.

$k^2$이 최대가 되려면 $10a^2-6a+4$가 최소이어야 한다.
$$10a^2-6a+4=10\left(a-\frac{3}{10}\right)^2+\frac{31}{10}$$
이므로 $a=\dfrac{3}{10}$일 때 최솟값 $\dfrac{31}{10}$을 갖는다.
이때 $2a^2+2a=\dfrac{18}{100}+\dfrac{60}{100}=\dfrac{78}{100}\le1$이므로 ㉡을 만족시키고,
㉠에서 $b=\dfrac{11}{100}\ge0$이다.
즉, $a=\dfrac{3}{10}$, $b=\dfrac{11}{100}$일 때 확률분포가 존재하고 $\mathrm{V}(X)=1$이므로 조건을 만족시킨다.

따라서 $k^2$의 최댓값은 $\dfrac{10}{31}$이고 $p=31$, $q=10$이므로
$p+q=41$

정답 41
