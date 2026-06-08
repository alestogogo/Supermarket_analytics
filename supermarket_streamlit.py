#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Apr 17 11:35:24 2026

@author: GK
"""
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Load data
data = pd.read_csv('/Users/gouri-mr/Supermarket.csv')

#Sidebar
st.sidebar.title("Hypothesis")
hypothesis = st.sidebar.radio("Select a hypothesis", 
            ["Electronic products have the highest profit margin compared to other product categories.",
             "Member customers create more profit than non member customers.",
             "Female customers spend more than male customers.",
             "The company's profit is more on weekends than on weekdays.",
             "Sales are higher during certain time of the day.",
             "Customer rating increases with the increase in quantity of items sold."])

#Main page
st.title("Supermaket sales dashboard")

#Hypothesis 1
if hypothesis == 'Electronic products have the highest profit margin compared to other product categories.':
    #groupby Product line and gross income
    data_pg = data.groupby('Product line')['gross income'].sum()
    
    # Create a barplot of customer type and gross income
    fig,ax = plt.subplots()
    plt.figure(figsize=(7,6))
    ax.bar(data_pg.index,data_pg.values)
    ax.set_title('Relationship between Product line and Profit')
    ax.set_xlabel('Product line')
    ax.set_ylabel('Profit')
    ax.tick_params(axis='x', rotation=55)  # rotate x-axis label
    st.pyplot(fig)
    
    #Conclusion
    st.write("The hypothesis is not supported as Food and Beverage products have the highest profit margin.")

    
#Hypothesis 2
elif hypothesis == 'Member customers create more profit than non member customers.':
    #groupby Customer type and gross income
    data_cg = data.groupby('Customer type')['gross income'].mean()
    
    # Create a barplot of customer type and gross income
    fig,ax = plt.subplots()
    ax.bar(data_cg.index,data_cg.values)
    #ax.bar('Customer type','gross income',data=data)
    ax.set_title('Relationship between Customer type and Profit')
    ax.set_xlabel('Customer type')
    ax.set_ylabel('Profit')
    st.pyplot(fig)
    
    #Conclusion
    st.write("The hypothesis is supported as member customers generate more profit.")

#Hypothesis 3
elif hypothesis == 'Female customers spend more than male customers.':
    #groupby Gender and gross income
    data_gg = data.groupby('Gender')['gross income'].mean()
    
    # Create a barplot of customer type and gross income
    fig,ax = plt.subplots()
    ax.bar(data_gg.index,data_gg.values)
    ax.set_title('Relationship between Gender and Profit')
    ax.set_xlabel('Gender')
    ax.set_ylabel('Profit')
    st.pyplot(fig)
    
    #Conclusion
    st.write("The hypothesis is supported as female customers generate more profit.")
    

#Hypothesis 4
elif hypothesis == "The company's profit is more on weekends than on weekdays.":
    #Extract dayname from Date column
    data['dayname']=pd.DatetimeIndex(data['Date']).day_name()
    #groupby Dayname and sales
    data_ds = data.groupby('dayname')['Sales'].sum()
    order = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
    data_ds = data_ds.reindex(order)
    
    # Create a lineplot of customer type and gross income
    fig,ax = plt.subplots()
    ax.plot(data_ds.index,data_ds.values)
    ax.set_title('Daily Sales')
    ax.set_xlabel('Dayname')
    ax.set_ylabel('Sales')
    st.pyplot(fig)
    
    #Conclusion
    st.write("TThe hypothesis is partially supported as the company's profit is higher on Saturday although Sunday sales are not significantly higher than weekday sales.")
    
#Hypothesis 5
elif hypothesis == "Sales are higher during certain time of the day.":
    #Extract hour from Time column
    data['hour']=pd.DatetimeIndex(data['Time']).hour
    #groupby hour and sales
    data_hs = data.groupby('hour')['Sales'].sum()
    
    # Create a lineplot of customer type and gross income
    fig,ax = plt.subplots()
    ax.plot(data_hs.index,data_hs.values)
    ax.set_title('Hourly Sales')
    ax.set_xlabel('Hour')
    ax.set_ylabel('Sales')
    st.pyplot(fig)
    
    #Conclusion
    st.write("The hypothesis is supported as sales are higher during certain time of the day.")

#Hypothesis 6
elif hypothesis == 'Customer rating increases with the increase in quantity of items sold.':
    
    #Create a box plot of rating by quantity of items sold
    fig, ax = plt.subplots()
    sns.boxplot(x='Quantity', y='Rating',data=data,ax=ax)
    ax.set_title('Relationship of Customer rating with Quantity of items sold')
    ax.set_xlabel('Quantity sold')
    ax.set_ylabel('Customer rating')
    st.pyplot(fig)

    #Conclusion
    st.write("The hypothesis is not supported as there is no relation between quantity of items sold and customer rating.")











