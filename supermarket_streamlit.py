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
from scipy import stats

#Load data
data = pd.read_csv('/Users/gouri-mr/Supermarket.csv')

#Sidebar
st.sidebar.title("Hypothesis")
hypothesis = st.sidebar.radio("Select a hypothesis", 
            ["Electronic products have the highest profit margin compared to other product categories.",
             "Member customers generate more profit than non member customers.",
             "Female customers generate more profit than male customers.",
             "The company's profit is more on weekends than on weekdays.",
             "Profit is higher during certain time of the day.",
             "Customer rating increases with the increase in quantity of items sold."]
)

#Main page
st.title("Supermaket sales dashboard")

#Hypothesis 1
if hypothesis == 'Electronic products have the highest profit margin compared to other product categories.':
    #groupby Product line and gross income
    data_pg = data.groupby('Product line')['gross income'].sum()
    
    # Create a barplot of product line and gross income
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
elif hypothesis == 'Member customers generate more profit than non member customers.':
    # Create a boxplot of customer type and gross income
    fig,ax = plt.subplots()
    sns.boxplot(x='Customer type', y='gross income', data=data, ax=ax)
    ax.set_title('Relationship between Customer type and Profit')
    ax.set_xlabel('Customer type')
    ax.set_ylabel('Profit')
    st.pyplot(fig)

    member = data[data['Customer type']=='Member']['gross income']
    non_member = data[data['Customer type']=='Normal']['gross income']
    t_stat, p_value = stats.ttest_ind(member, non_member)
    st.subheader("Statistical Test Results")
    col1, col2 = st.columns(2)
    col1.metric("T-statistic", f"{t_stat:.3f}")
    col2.metric("P-value", f"{p_value:.3f}")

    #Conclusion
    if p_value < 0.05:
        st.success(f" The statistical test also gives significant results (p = {p_value:.3f} < 0.05). There is evidence that \
                   member customers generate more profit than non-member customers along with the visual representation.")
        st.write("The hypothesis is supported as member customers generate significantly higher profit.")
    else:
        st.warning(f" The statistical test gives non-significant results (p = {p_value:.3f} >= 0.05)")
        st.write("The hypothesis is not strongly supported as there is insufficient evidence at the 5% significance level to \
                 conclude that member customers generate more profit. While a difference in mean profit \
                 for member customers exists, it doesn't reach statistical significance.")


#Hypothesis 3
elif hypothesis == 'Female customers generate more profit than male customers.':
    # Create a boxplot of gender and gross income
    fig,ax = plt.subplots()
    sns.boxplot(x='Gender', y='gross income', data=data, ax=ax)
    ax.set_title('Relationship between Gender and Profit')
    ax.set_xlabel('Gender')
    ax.set_ylabel('Profit')
    st.pyplot(fig)

    female = data[data['Gender']=='Female']['gross income']
    male = data[data['Gender']=='Male']['gross income']
    t_stat, p_value = stats.ttest_ind(female, male)
    st.subheader("Statistical Test Results")
    col1, col2 = st.columns(2)
    col1.metric("T-statistic", f"{t_stat:.3f}")
    col2.metric("P-value", f"{p_value:.3f}")

    #Conclusion
    if p_value < 0.05:
        st.success(f" The statistical test gives significant results (p = {p_value:.3f} < 0.05) along with the visual representation.")
        st.write("The hypothesis is supported as female customers generate significantly higher profit.")
    else:
        st.warning(f" The statistical test gives non-significant results (p = {p_value:.3f} >= 0.05).")
        st.write("The hypothesis is not strongly supported as there is insufficient evidence at the 5% significance level to  \
                 conclude that female customers generate significantly higher profit than male customers.")

#Hypothesis 4
elif hypothesis == "The company's profit is more on weekends than on weekdays.":
    #Extract dayname from Date column
    data['dayname']=pd.DatetimeIndex(data['Date']).day_name()
    #groupby Dayname and gross income
    data_dg = data.groupby('dayname')['gross income'].sum()
    order = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
    data_dg = data_dg.reindex(order)
    
    # Create a lineplot of dayname and gross income
    fig,ax = plt.subplots()
    ax.plot(data_dg.index,data_dg.values)
    ax.set_title('Daily Profit')
    ax.set_xlabel('Dayname')
    ax.set_ylabel('Profit')
    st.pyplot(fig)
    
    #Conclusion
    st.write("The hypothesis is partially supported as the company's profit is higher on Saturday although Sunday profit is not significantly higher than weekday profit.")
    
#Hypothesis 5
elif hypothesis == "Profit is higher during certain time of the day.":
    #Extract hour from Time column
    data['hour']=pd.DatetimeIndex(data['Time']).hour
    #groupby hour and gross income
    data_hg = data.groupby('hour')['gross income'].sum()
    
    # Create a lineplot of hour and gross income
    fig,ax = plt.subplots()
    ax.plot(data_hg.index,data_hg.values)
    ax.set_title('Hourly Profit')
    ax.set_xlabel('Hour')
    ax.set_ylabel('Profit')
    st.pyplot(fig)
    
    #Conclusion
    st.write("The hypothesis is supported as profit is higher during certain time of the day.")

#Hypothesis 6
elif hypothesis == 'Customer rating increases with the increase in quantity of items sold.':
    
    #Create a regression plot of rating by quantity of items sold
    fig, ax = plt.subplots()
    sns.regplot(x='Quantity', y='Rating',data=data,ax=ax,x_jitter=0.3, y_jitter=0.15,
                scatter_kws = {'alpha':0.15, 's':15}, line_kws = {'color':'red'})
    ax.set_title('Relationship of Customer rating with Quantity of items sold')
    ax.set_xlabel('Quantity sold')
    ax.set_ylabel('Customer rating')
    st.pyplot(fig)

    #Conclusion
    st.write("The hypothesis is not supported as there is no meaningful relation between quantity of items sold and customer rating.")











