28. 출제의도 : 두 점 사이의 거리와 지수 꼴을 포함한 수열의 극한값을 구할 수 있는가?

정답풀이 :
점 $\mathrm{P}_n$은 곡선 $y=\sqrt x$ 위의 점이고 $x$좌표가 $4^n$이므로
$$\mathrm{P}_n(4^n,\ 2^n)$$
두 점 사이의 거리 공식에 의하여
$$\begin{aligned}L_n^2&=(4^{n+1}-4^n)^2+(2^{n+1}-2^n)^2\\&=(3\times4^n)^2+(2^n)^2\\&=9\times16^n+4^n\end{aligned}$$
극한값을 구하기 위해 분모와 분자를 가장 빠르게 커지는 항인 $16^n$으로 나누면
$$\begin{aligned}\lim_{n\to\infty}\left(\frac{L_{n+1}}{L_n}\right)^2&=\lim_{n\to\infty}\frac{9\times16^{n+1}+4^{n+1}}{9\times16^n+4^n}\\&=\lim_{n\to\infty}\frac{144+4\times\left(\frac14\right)^n}{9+\left(\frac14\right)^n}\\&=\frac{144}{9}=16\end{aligned}$$

정답 16
