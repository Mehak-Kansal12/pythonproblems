#Q5: You receive multiple day-wise sales totals for a shop as integers. Compute a summary with:
#Total sales (sum)
#Max sale day value
#Min sale day value
#Use reduce exactly once to compute all three in a single pass over the list (accumulator as a tuple). If the list is empty, print No data.
daysale=list(map(int,input().split()))
Totalsales=lambda s:sum(s),daysale
Max=lambda m:max(m),daysale
min=lambda m:min(m),daysale
a=(Totalsales,Max,min)
print(a)