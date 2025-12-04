import matplotlib.pylab as plt
# ager hamko multipel  deta set ko check karana ho to esks used karte h lo 2 you can quecali anlyes data set to gether
x = [1,2,3,4]
y = [10,20,15,25]
plt.subplot(1,2,1) #1row ke 2nd column ke 1st position num
plt.plot(x,y)
plt.title('line charet')
plt.subplot(1,2,2) # 1st row,2ndcolumn,2ndposition
plt.bar(x,y)
plt.title('bar chart')
plt.tight_layout()
plt.tight_layout()
plt.show()
# yeske pahle wala sabi  data ko pritnkar ke uske bad hamlog eske niche ka data ko print karege 
fig,ax = plt.subplot(1,2, figsize = (10,5))
x = [1,2,3,4]
y = [10,20,15,25]
ax[0].plot(x,y) # eske under hamlog , laga ke color ko bhi pass kara sakte h lo
ax[0].set_title('Line plot')

ax[1].bar(x,y) # eske under hamlog , laga ke color ko bhi pass kara sakte h lo
ax[1].set_title('Bar chart')
plt.tight_layout()
plt.show()