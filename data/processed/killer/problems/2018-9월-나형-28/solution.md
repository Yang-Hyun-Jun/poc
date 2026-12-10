28. 출제의도 : 이산확률변수의 기댓값의 정의를 이용하여 기댓값을 구할 수 있는가?

정답풀이 :
확률변수 $X$가 가지는 값이 $1,\ 2,\ 3,\ 4,\ 5$이므로
$$\sum_{k=1}^{5}\mathrm{P}(X=k)=1,\quad \sum_{k=1}^{5}k\,\mathrm{P}(X=k)=\mathrm{E}(X)=4$$
먼저 주어진 $\mathrm{P}(Y=k)$가 확률분포가 되는지 확인하면
$$\sum_{k=1}^{5}\mathrm{P}(Y=k)=\frac{1}{2}\sum_{k=1}^{5}\mathrm{P}(X=k)+5\times\frac{1}{10}=\frac{1}{2}+\frac{1}{2}=1$$
이다.
기댓값의 정의에 의하여
$$\mathrm{E}(Y)=\sum_{k=1}^{5}k\,\mathrm{P}(Y=k)$$
$$=\frac{1}{2}\sum_{k=1}^{5}k\,\mathrm{P}(X=k)+\frac{1}{10}\sum_{k=1}^{5}k$$
$$=\frac{1}{2}\times4+\frac{1}{10}\times15=\frac{7}{2}$$
따라서 $a=\dfrac{7}{2}$이므로
$$8a=28$$

정답 28
