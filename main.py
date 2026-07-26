def main():
    import pandas as pd
    customer_master = pd.read_csv("customer_master.csv")
    print(customer_master.head())
    items_master = pd.read_csv("item_master.csv")
    print(items_master.head())
    transaction_1 = pd.read_csv("transaction_1.csv")
    print(transaction_1.head())
    transaction_2 = pd.read_csv("transaction_2.csv")
    print(transaction_2.head())
    
    transaction = pd.concat([transaction_1,transaction_2],ignore_index=True)
    print(transaction.head())
    
    transaction_detail_1 = pd.read_csv("transaction_detail_1.csv")
    transaction_detail_2 = pd.read_csv("transaction_detail_2.csv")
    print(transaction_detail_1.head())
    print(transaction_detail_2.head())  

        
    transaction_detail = pd.concat([transaction_detail_1,transaction_detail_2],ignore_index=True)
    print(transaction_detail.head())    
    

    join_data = pd.merge(transaction_detail,transaction,on="transaction_id",how="left")
    print(join_data.head())

    join_data = pd.merge(join_data,customer_master,on="customer_id",how="left")
    join_data = pd.merge(join_data,items_master,on="item_id",how="left")

    print(join_data.head())


    join_data["price"] = join_data["quantity"]*join_data["item_price"] 
    print(join_data[["quantity","item_price","price"]].head())

    #合計を求める
    print(join_data["price"].sum())
    print(transaction["price"].sum())

    #NUll値の確認
    print(join_data.isnull().sum())

    #統計量の確認   
    print(join_data.describe()) 

    print(join_data.dtypes)
    
    #日時の変換
    join_data["payment_date"] = pd.to_datetime(join_data["payment_date"])
    join_data["payment_month"] = join_data["payment_date"].dt.strftime("%Y-%m")
    print(join_data[["payment_date","payment_month"]].head())

    #月別の売上を求める
    print(join_data.pivot_table(index="payment_month",values="price",aggfunc="sum"))
    
    #顧客別・性別売上を求める
    print(join_data.pivot_table(index="customer_id",columns="gender",values="price",aggfunc="sum"))

    #商品別・性別売上を求める
    print(join_data.pivot_table(index="item_id",columns="gender",values="price",aggfunc="sum"))


    graph_data = pd.pivot_table(join_data,
        index="payment_month",
        columns="item_name",
        values="price",
        aggfunc="sum")
    print(graph_data.head())
    
    import matplotlib.pyplot as plt
    import matplotlib
    matplotlib.rcParams["font.family"] = "MS Gothic"

    plt.plot(list(graph_data.index),
        graph_data["PC-A"],label="PC-A")
    
    plt.plot(list(graph_data.index),
        graph_data["PC-B"],label="PC-B")
    
    plt.plot(list(graph_data.index),
        graph_data["PC-C"],label="PC-C")
    
    plt.plot(list(graph_data.index),
        graph_data["PC-D"],label="PC-D")

    plt.plot(list(graph_data.index),
        graph_data["PC-E"],label="PC-E")
    
    plt.xlabel("月")
    plt.ylabel("売上")
    plt.title("月別売上")
    plt.legend()
    plt.show()
    
    #男女別月別売上を求める
    graph_data_gender = pd.pivot_table(join_data,index="payment_month",columns="gender",values="price",aggfunc="sum")
    print(graph_data_gender.head())   

if __name__ == "__main__":
    main()
