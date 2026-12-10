28. 출제의도 : 역함수의 미분법과 함수의 최댓값을 이용하여 미분계수를 구할 수 있는가?

정답풀이 :
조건 (가)에서 $f(x-g(x))=x$이고 $f(x)$는 역함수를 가지므로
$$x-g(x)=f^{-1}(x),\ g(x)=x-f^{-1}(x) \quad ⋯⋯ ㉠$$
이다.
$g(x)=\dfrac{1}{b}$인 양수 $x$의 개수를 조사하자.
㉠에서 $g(x)=\dfrac{1}{b}$이려면 $f^{-1}(x)=x-\dfrac{1}{b}$, 즉 $f\left(x-\dfrac{1}{b}\right)=x$이어야 한다.
$s=x-\dfrac{1}{b}$이라 하면 $f(s)=s+\dfrac{1}{b}$에서
$$ase^{-bs}=\frac{1}{b} \quad ⋯⋯ ㉡$$
이고, $x>0$이려면 $s>-\dfrac{1}{b}$이어야 한다.
$h(s)=ase^{-bs}$라 하면 $s\le0$일 때 $h(s)\le0<\dfrac{1}{b}$이므로 ㉡의 해는 양수이다.
$h'(s)=ae^{-bs}(1-bs)$이므로 $h(s)$는 $0<s<\dfrac{1}{b}$에서 증가하고 $s>\dfrac{1}{b}$에서 감소하며, $s=\dfrac{1}{b}$에서 최댓값 $\dfrac{a}{be}$를 갖는다.
또 $h(0)=0$이고 $\displaystyle\lim_{s\to\infty}h(s)=\lim_{s\to\infty}\frac{a}{b}\times bse^{-bs}=0$이다.
따라서 $\dfrac{a}{be}>\dfrac{1}{b}$이면 ㉡의 해가 $2$개, $\dfrac{a}{be}<\dfrac{1}{b}$이면 $0$개이므로 조건 (나)를 만족시키려면
$$\frac{a}{be}=\frac{1}{b},\ a=e$$
이어야 하고, 이때 ㉡의 해는 $s=\dfrac{1}{b}$뿐이다.
즉, $g(k)=\dfrac{1}{b}$인 양수 $k$는
$$k=s+\frac{1}{b}=\frac{2}{b}$$
이다.
$f(k)=k+1$에서 $ake^{-bk}=1$이므로 $e\times\dfrac{2}{b}\times e^{-2}=1$, $b=\dfrac{2}{e}$이다.
그러므로 $k=e$이고 $g(k)=\dfrac{1}{b}=\dfrac{e}{2}$이다.
이때 $f'(x)=ae^{-bx}(1-bx)+1$이고 $\{f'(x)\}'=abe^{-bx}(bx-2)$이므로 $f'(x)$는 $x=\dfrac{2}{b}$에서 최솟값 $1-\dfrac{a}{e^2}$을 갖는다.
$0<a<e^2$이므로 $f'(x)>0$이고 $f(x)$는 증가하여 역함수를 갖는다.
㉠에서 역함수의 미분법에 의하여
$$g'(x)=1-\frac{1}{f'(f^{-1}(x))}$$
이다.
$f(k)=k+1$이므로 $f^{-1}(k+1)=k=e$이고
$$f'(e)=e\times e^{-2}\times(1-2)+1=1-\frac{1}{e}=\frac{e-1}{e}$$
이므로
$$g'(k+1)=1-\frac{e}{e-1}=-\frac{1}{e-1}$$
이다.
따라서
$$g(k)+g'(k+1)=\frac{e}{2}-\frac{1}{e-1}=\frac{e^2-e-2}{2(e-1)}=\frac{(e+1)(e-2)}{2(e-1)}$$

정답 ④
