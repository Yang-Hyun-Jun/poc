30. 출제의도 : 정적분의 성질과 등비급수를 이용하여 수열의 극한값에 대한 조건을 만족시키는 자연수를 구할 수 있는가?

정답풀이 :
$n\le x<n+1$ ($n$은 $0$ 이상의 정수)에서 $t=x-n$이라 하면 $0\le t<1$이고
$f(t)-t=\dfrac{3t-t^2}{2}-t=\dfrac{t-t^2}{2}$
이다.
따라서 조건 (나)에서 $n\ge 1$일 때
$g(x)=x+\dfrac{t-t^2}{2^{n+1}}$
이고, 조건 (가)에서 $0\le x<1$일 때 $g(x)=f(x)=x+\dfrac{x-x^2}{2}$이므로 이 식은 $n=0$일 때도 성립한다.
또 $5\le x<k$에서
$h(x)=2x-g(x)=x-\dfrac{t-t^2}{2^{n+1}}$
이다.
이때
$$\int_n^{n+1}\{(x-n)-(x-n)^2\}dx=\int_0^1(t-t^2)\,dt=\frac{1}{2}-\frac{1}{3}=\frac{1}{6}$$
이므로 각 구간 $[n, n+1]$에서
$$\int_n^{n+1}h(x)\,dx=\int_n^{n+1}x\,dx\pm\frac{1}{6\times 2^{n+1}}$$
이다. 여기서 부호는 $5\le n\le k-1$이면 $-$, 그 외에는 $+$이다.

$n>k$일 때
$$a_n=\int_0^n x\,dx+\sum_{j=0}^{n-1}\frac{1}{6\times 2^{j+1}}-2\sum_{j=5}^{k-1}\frac{1}{6\times 2^{j+1}}$$
이고 $\displaystyle\int_0^n x\,dx=\frac{n^2}{2}$이므로
$$2a_n-n^2=\sum_{j=0}^{n-1}\frac{1}{3\times 2^{j+1}}-\frac{2}{3}\sum_{j=5}^{k-1}\frac{1}{2^{j+1}}$$
첫째 항은 첫째항이 $\dfrac{1}{6}$, 공비가 $\dfrac{1}{2}$인 등비수열의 합이므로
$$\lim_{n\to\infty}(2a_n-n^2)=\frac{\frac{1}{6}}{1-\frac{1}{2}}-\frac{2}{3}\left(\frac{1}{2^6}+\frac{1}{2^7}+\cdots+\frac{1}{2^k}\right)$$
$$=\frac{1}{3}-\frac{2}{3}\left(\frac{1}{2^5}-\frac{1}{2^k}\right)$$
이 값이 $\dfrac{241}{768}$이어야 하므로
$$\frac{2}{3}\left(\frac{1}{32}-\frac{1}{2^k}\right)=\frac{1}{3}-\frac{241}{768}=\frac{15}{768}$$
$$\frac{1}{32}-\frac{1}{2^k}=\frac{15}{512}$$
$$\frac{1}{2^k}=\frac{16}{512}-\frac{15}{512}=\frac{1}{512}$$
따라서 $k=9$이고, 이는 $k\ge 6$을 만족시킨다.

정답 9
