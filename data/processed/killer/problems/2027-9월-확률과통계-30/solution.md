30. 출제의도 : 표본평균의 평균과 분산을 이용하여 확률의 합을 구할 수 있는가?

정답풀이 :
주어진 합을 표본평균 $\overline{X}$의 평균과 분산으로 나타내자.
$\overline{X}$가 가질 수 있는 값은 $\dfrac{k}{5}$ $(k=0,\ 1,\ 2,\ \cdots,\ 10)$이고, $k=0$일 때 $k^2\times\mathrm{P}\left(\overline{X}=0\right)=0$이므로
$\sum_{k=1}^{10}\left(k^2\times\mathrm{P}\left(\overline{X}=\dfrac{k}{5}\right)\right)=25\sum_{k=0}^{10}\left(\left(\dfrac{k}{5}\right)^2\times\mathrm{P}\left(\overline{X}=\dfrac{k}{5}\right)\right)=25\,\mathrm{E}\left(\overline{X}^2\right)$
이다.
주머니에서 꺼낸 공에 적혀 있는 수를 확률변수 $X$라 하면 $X$는 $0$, $1$, $2$를 각각 확률 $\dfrac{1}{3}$로 가지므로
$\mathrm{E}(X)=\dfrac{0+1+2}{3}=1$
$\mathrm{V}(X)=\dfrac{0+1+4}{3}-1^2=\dfrac{2}{3}$
이다.
$\overline{X}$는 크기가 $5$인 표본의 표본평균이므로
$\mathrm{E}\left(\overline{X}\right)=1$, $\mathrm{V}\left(\overline{X}\right)=\dfrac{1}{5}\times\dfrac{2}{3}=\dfrac{2}{15}$
따라서
$\mathrm{E}\left(\overline{X}^2\right)=\mathrm{V}\left(\overline{X}\right)+\left\{\mathrm{E}\left(\overline{X}\right)\right\}^2=\dfrac{2}{15}+1=\dfrac{17}{15}$
$a=25\times\dfrac{17}{15}=\dfrac{85}{3}$
$6\times a=170$

정답 170
