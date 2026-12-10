29. 출제의도 : 확률밀도함수의 성질을 이용하여 연속확률변수의 확률을 구할 수 있는가?

정답풀이 :
확률밀도함수의 그래프와 $x$축으로 둘러싸인 부분의 넓이는 $1$이다.
$g(x)=k-f(x)$ $(0\le x\le6)$이므로 $y=g(x)$의 그래프와 $x$축 및 두 직선 $x=0$, $x=6$으로 둘러싸인 부분의 넓이는
$6k-1$
이고 이 값이 $1$이어야 하므로
$6k-1=1$, 즉 $k=\dfrac13$
이때 $f(x)\le\dfrac14<\dfrac13$이므로 $0\le x\le6$에서 $g(x)>0$이다.

따라서 구하는 확률은
$\mathrm{P}(6k\le Y\le15k)=\mathrm{P}(2\le Y\le5)$
이고, 이는 구간 $[2,\ 5]$에서 $y=g(x)$의 그래프 아래의 넓이이므로
$\mathrm{P}(2\le Y\le5)=\dfrac13\times3-(\text{구간 }[2,\ 5]\text{에서 }y=f(x)\text{의 그래프 아래의 넓이})$
로 구할 수 있다.
$0\le x\le3$에서 $f(x)=\dfrac{x}{12}$이므로 $f(2)=\dfrac16$이고, 구간 $[2,\ 5]$에서 $y=f(x)$의 그래프 아래의 넓이는
$\dfrac12\times\left(\dfrac16+\dfrac14\right)\times1+2\times\dfrac14=\dfrac{5}{24}+\dfrac12=\dfrac{17}{24}$
따라서
$\mathrm{P}(2\le Y\le5)=1-\dfrac{17}{24}=\dfrac{7}{24}$
이므로 $p=24$, $q=7$이고
$p+q=31$

정답 31
