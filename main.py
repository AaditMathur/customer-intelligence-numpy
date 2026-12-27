import numpy as np
n=100
age=np.random.randint(18,61,n)
income=np.random.randint(20,151,n)
score=np.random.randint(1,101,n)
purchases=np.random.randint(1,51,n)
order_value=np.random.randint(200,5001,n)
customers=np.column_stack((age,income,score,purchases,order_value))
features=np.array(["age","income","score","purchases","order value"])
#segmentation of customers according to the spending score
def segementation(customers):
    spending_score=customers[:,2]
    low_mask=spending_score<=30
    medium_mask=(spending_score>30) & (spending_score<=70)
    high_mask=spending_score>70
    print("Low % :",np.mean(low_mask)*100)
    print("High % :",np.mean(high_mask)*100)
    print("Medium % :",np.mean(medium_mask)*100)
#statistical analysis
def stats(customers,features):
    #mean
    means = np.mean(customers, axis=0)
    for i in range(5):
        print(features[i],":",means[i])
    #median
    medians = np.median(customers, axis=0)
    for i in range(5):
        print(features[i],":",medians[i])
    #std deviation
    std=np.std(customers,axis=0)
    for i in range(5):
        print(features[i],":",std[i])
    #highest std deviation
    cv=(std/means)*100
    for i in range(5):
        print(features[i],":",cv[i],"%")
    highest_cv=np.argmax(cv)
    print(features[highest_cv],cv[highest_cv])
    #percentile
    p1=np.percentile(customers[:,2],25)
    p2=np.percentile(customers[:,2],50)
    p3=np.percentile(customers[:,2],75)
    print("25th percentile:",p1)
    print("50th percentile:",p2)
    print("75th percentile:",p3)
#Feature relationships
def relations(customers):
    income_r=customers[:,1]
    score_r=customers[:,2]
    relation_matrix=np.corrcoef(income_r,score_r)
    print("The matrix made for relation between income and spending score:",relation_matrix)
    relation=relation_matrix[0,1]
    print("Relation between income and spending score:",relation)

#Feature normalization
def scaling(customers):
    #Technique used currently is min max normalization 
    feature_min=np.min(customers,axis=0)
    feature_max=np.max(customers,axis=0)
    print(feature_min,feature_max)
    normalized=(customers-feature_min)/(feature_max-feature_min)
    print("The results we get after applying min max scaling:",normalized[:5])

    #Standardization(Z-Score scaling)
    deviation=np.std(customers,axis=0)
    mean=np.mean(customers,axis=0)
    standardized=(customers-mean)/deviation
    print("The results we get after applying standardization(z-score scaling)",standardized[:5])

#Ranking customers
def ranking(customers):
    purchase=customers[:,3]
    value=customers[:,4]
    total=purchase*value
    print(total.shape)
    sorted_total_indices=np.argsort(total)[::-1]
    sorted_total=total[sorted_total_indices]
    for i in range(len(total)):
        print("Rank",i+1,"customer Index:",sorted_total_indices[i],"Total Spending:",sorted_total[i],end="\n")

#Final report  
def overview(customers,features):
    print("-------------------------------------------DATASET OVERVIEW-------------------------------------------")
    total_customers=len(customers[:])
    total_features=len(features)
    print("Total Customers:",total_customers)
    print("Total Features:",total_features)
    for i in range(total_features):
        print(i+1,features[i])
    print("Shape:",np.shape(customers))
    print("Number of Dimensions:",np.ndim(customers))

while True:
    print('''1.Data Overview
                 2. Statistical analysis
                 3. Segmentation of Customers
                 4.Correlation between Customers
                 5.Ranking of Customers
                 6.Scaling techniques and their results
                 7.Exit''')
    print("Enter your choice:")
    choice=int(input())
    if choice==1:
        overview(customers)
    elif choice==2:
        stats(customers,features)
    elif choice==3:
        segementation(customers)
    elif choice==4:
        relations(customers)
    elif choice==5:
        ranking(customers)
    elif choice==6:
        scaling(customers)
    elif choice==7:
        break
    else:
        print("Invalid Choice, Choose from the given options")

    
