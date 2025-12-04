# eska uesed hamlog corelation betwen two variabels in sctter plot like(advtigement vs sales , tempratuew vs icecrem sales etc)
import matplotlib.pylab as plt
houres_studies = [1,2,3,4,5,6,7,8]
exam_scores = [50,55,60,65,70,75,80,85]
# scater plot ko plot kar rahe h lo
#plt.scatter(houres_studies,exam_scores,color='green',marker='o',label='Student Data')
plt.scatter(houres_studies,exam_scores,color='red',marker='^',label='Student Data')
plt.xlabel('Houres Studes')
plt.ylabel('exam_scores')
plt.title('Relationship betwn  study time and Exam score')
plt.legend()
plt.grid(True)
plt.show()

# eske uper ko ak bar print kare or dusari bar esko print kare jo niche wala h usko print kare
plt.scatter([1,2,3],[50,60,70],color='blue',label='classA')
plt.scatter([1,2,3],[45,50,52],color='blue',label='classB')
plt.xlabel('houres_studies')
plt.ylabel('exam_scores')
plt.title('compresion of two classes')
plt.legend()
plt.grid(True)
plt.show()
