28. 출제의도 : 급수의 합의 극한과 정적분의 관계를 이용하여 극한값을 구할 수 있는가?

정답풀이 :
주어진 식을 정적분으로 나타내기 위하여 $\frac{1}{n}$과 $\frac{k}{n}$에 대한 식으로 정리하자.
$$\frac{k}{n^2}f\left(\frac{k}{n}\right)=\frac{k}{n}f\left(\frac{k}{n}\right)\times\frac{1}{n}$$
이므로 $g(x)=xf(x)$라 하면
$$\lim_{n\to\infty}\sum_{k=1}^{n}\frac{k}{n^2}f\left(\frac{k}{n}\right)=\lim_{n\to\infty}\sum_{k=1}^{n}g\left(\frac{k}{n}\right)\frac{1}{n}$$
이다.
이는 닫힌구간 $[0,\ 1]$을 $n$등분하였을 때 각 소구간의 오른쪽 끝점에서의 함숫값 $g\left(\frac{k}{n}\right)$과 소구간의 길이 $\frac{1}{n}$의 곱의 합의 극한이므로
$$\lim_{n\to\infty}\sum_{k=1}^{n}g\left(\frac{k}{n}\right)\frac{1}{n}=\int_0^1 g(x)\,dx$$
이다.
따라서 구하는 값은
$$\int_0^1 xf(x)\,dx=\int_0^1(4x^3+6x^2+32x)\,dx$$
$$=\Big[x^4+2x^3+16x^2\Big]_0^1$$
$$=1+2+16=19$$

정답 19
