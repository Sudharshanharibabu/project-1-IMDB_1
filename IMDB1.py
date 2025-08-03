import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import mysql.connector as db
from sqlalchemy import create_engine
import os
#create title page

st.markdown("<h1 style = text-align: Center;>IMDB 2024 Data Scraping and Visualizations</h1>",unsafe_allow_html=True)




#db connection
dbconnection = None # Initialize dbconnection to None
engine= None
try:
    dbconnection=db.connect(

    host='localhost',
    database='mat',
    user='Sudharshan',
    password='Sudha@2020',

    

)
#Create  A SQLAlchmey engine for pandas
  
    st.success('Successfully connected to database!')
    # Create SQLAlchemy engine for pandas
    # Format: 'mysql+mysqlconnector://user:password@host/database'
    db_url = "mysql+mysqlconnector://Sudharshan:Sudha%402020@localhost/mat"
    engine = create_engine(db_url)

except Exception as e: 
    st.error(f'database connection failed: {e}')

# Function to load data from the database with caching
# This prevents the app from re-querying the database on every interaction.
@st.cache_data
def load_data():
    if engine:
        try:
            query = "SELECT * FROM IMDB_1"
            data = pd.read_sql(query, engine)
            return data
        except Exception as e:
            st.error(f"Error loading data from the database: {e}")
            return pd.DataFrame() # Return an empty DataFrame on error
    return pd.DataFrame()


#create a sidebar choose options
r =  st.sidebar.radio(label="choose an option",options = ("Visualization","Filtration"))

if r== 'Visualization':
    query_option=st.sidebar.radio(label='sql_query',options=([ 'Top 10 movies with the highest ratings and voting counts',
                                                                                'count of movies each geners',
                                                                                'average duration of movies in each genres',
                                                                                'the highest average voting among the genres',
                                                                                'Rating Distribution',
                                                                                'the top-rated movie for each genre in a table',
                                                                                'Genre with highest total  voting and  counts',
                                                                                'the shortest and longest movie based on duration',
                                                                                'COMPARE AVERAGE RATINGS ACROSS GENERS',
                                                                                'RELATIONSHIP BETWEEN RATINGS AND VOTING COUNTS' ])
                                                                                )

    #Query_1
    if query_option == "Top 10 movies with the highest ratings and voting counts":
                    st.subheader("Top 10 movies by Rating and Voting ")
                    if dbconnection and dbconnection.is_connected() and engine:# To check whether connection is ready and active and engine available
                        try:
                            #SQL Query for  Top 10 movies by Rating and Voting 
                            query_1= """
                                SELECT
                                    title,
                                    rating,
                                    voting
                                FROM
                                    IMDB_1
                                ORDER BY
                                    voting DESC, rating DESC
                                LIMIT 10;

                            """  
                            #Read result into Pandas_dataframe
                            top_movies_df = pd.read_sql_query(query_1,engine)

                            #display the dataframe into Streamlit
                            st.dataframe (top_movies_df,use_container_width=True)

                            #Create Visualization
                            st.markdown("---")
                            st.subheader("Visualization")

                            #Barchart for top 10 movies by Rating 
                            fig_rating,ax_rating = plt.subplots(figsize=(10,6))
                            sns.barplot(x="rating",y="title",data= top_movies_df.sort_values(by="rating"),ax=ax_rating,palette='viridis')
                            ax_rating.set_title ("Top 10 Movies by Rating")
                            ax_rating.set_xlabel("Rating")
                            ax_rating.set_ylabel("Movie Title")
                            st.pyplot(fig_rating)

            #Barchart for top 10 movies by Voting 
                            fig_voting,ax_voting = plt.subplots(figsize=(10,6))
                            sns.barplot(x="voting",y="title",data= top_movies_df.sort_values(by="voting"),ax=ax_voting,palette="magma")
                            ax_voting.set_title ("Top 10 Movies by Voting")
                            ax_voting.set_xlabel("Voting")
                            ax_voting.set_ylabel("Movie Title")
                            st.pyplot(fig_voting)
                        except Exception as e:
                                st.error(f"Error fectching or Visulization data :{e}")
                    else:
                        st.warning("Database connection is not active. Please connect the Database.")        

            #Query 2
    if query_option == "count of movies each geners":
                    st.subheader("count of movies each geners")
                    if dbconnection and dbconnection.is_connected() and engine:# To check whether connection is ready and active and engine available
                            try:
                                #SQL Query get count of movies each genres
                                query_2="""
                                        SELECT
                                            genre,
                                            COUNT(*)AS movie_count
                                        FROM 
                                            IMDB_1
                                        GROUP BY
                                            genre
                                        ORDER BY
                                            movie_count DESC;
                                """
                                #Read SQL query result into Pandas Dataframe
                                genres_count_df= pd.read_sql_query(query_2,engine)

                                #Display the Dataframe
                                st.dataframe(genres_count_df,use_container_width=True)

                                #Create visulaization
                                st.markdown("---")
                                st.subheader("Visualization")

                            # Bar chart for Movie Count by Genre
                                fig_genre, ax_genre = plt.subplots(figsize=(12, 7)) # Increased figure size for better readability
                                sns.barplot(x='movie_count', y='genre', data = genres_count_df, ax=ax_genre, palette='rocket',legend=False)
                                ax_genre.set_title('Number of Movies Per Genre')
                                ax_genre.set_xlabel('Number of Movies')
                                ax_genre.set_ylabel('Genre')
                                st.pyplot(fig_genre)
                            except Exception as e:
                                st.error(f"Error fetching or visualizing genre data: {e}")
                    else:
                      st.warning("Database connection is not active. Please check the connection.")

        #Query_3
    if query_option == "average duration of movies in each genres":
            st.subheader( "average duration of movies in each genres")
            if dbconnection and dbconnection.is_connected() and engine:
                try:
                        #SQL_query option to find  average duration of movies in each genre
                        query_3 = """
                                        SELECT 
                                            genre,AVG(duration/3600) as "average duration"
                                            FROM
                                                IMDB_1
                                            GROUP BY
                                                genre
                                            ORDER BY AVG(duration/3600) DESC;
                        """
                        #Read SQL query result into Pandas Dataframe
                        Average_genre_df= pd.read_sql_query(query_3,engine)

                        #Display the Dataframe
                        st.dataframe(Average_genre_df,use_container_width=True)

                        #Create Visulaization
                        st.markdown("---")
                        st.subheader("Visulaization")


        # Bar chart for Average Duration by Genre
                        fig_avg_duration, ax_avg_duration = plt.subplots(figsize=(12, 7))
                        sns.barplot(x="average duration", y="genre", data=Average_genre_df.sort_values(by="average duration", ascending=False), ax=ax_avg_duration, palette='cubehelix',legend=False )
                        ax_avg_duration.set_title("Average Duration of Movies in Each Genre (in hours)")
                        ax_avg_duration.set_xlabel("Average Duration (Hours)")
                        ax_avg_duration.set_ylabel("Genre")
                        st.pyplot(fig_avg_duration)

                except Exception as e:
                        st.error(f"Error fetching or visualizing average duration data: {e}")
            else:
                    st.warning("Database connection is not active. Please check the connection.")

            #Query_4

    if query_option == "the highest average voting among the genres":
        st.subheader("the highest average voting among the genres")
        if dbconnection and dbconnection.is_connected()and engine:
            try:
                    #Sql query options to find the highest average voting among the genres
                    query_4 = """
                                    SELECT 
                                    genre,AVG(voting) as "avg_voting"
                                    FROM IMDB_1
                                    GROUP BY
                                    genre
                                    ORDER by avg_voting DESC;
                        """
                    #Read SQL query result into Pandas Dataframe
                    avg_voting_df= pd.read_sql_query(query_4,engine)
                    
                    st.dataframe(avg_voting_df,use_container_width=True)
                    st.markdown("---")
                    st.subheader("Visulaization")
                    
        #Barchart for avg_voting by genre
                    fig_avg_voting,ax_avg_voting = plt.subplots(figsize=(12,7))
                    sns.barplot(x="avg_voting",y="genre",data= avg_voting_df.sort_values(by="avg_voting",ascending=False),ax=ax_avg_voting,palette="viridis",legend = False,)
                    ax_avg_voting.set_title("the higest AVG voting of genre")
                    ax_avg_voting.set_xlabel("Average Voting")
                    ax_avg_voting.set_ylabel("Genre")
                    st.pyplot(fig_avg_voting)
            except Exception as e: 
              st.error(f"Error fetching or visualizing average voting data: {e}")
            else:
                st.warning("Database connection is not active. Please check the connection")   


            #Query_5
    if query_option ==  "Rating Distribution" :
            st.subheader("Rating Distribution")
            if dbconnection and dbconnection.is_connected()and engine:
                try:
                    #Sql query options to find the highest average voting among the genres
                    query_5 = """
                                    SELECT 
                                        Rating 
                                    FROM 
                                        IMDB_1;
                                    
                            """
                    #Read SQL query result into Pandas Dataframe
                    Ratings_df = pd.read_sql_query(query_5,engine)

                    #Display the dataframe
                    st.dataframe(Ratings_df.head(),use_container_width=True)

                    st.markdown("---")
                    st.subheader("Visulaization")

            #Histogram for dominated genre
                    fig_hist,ax_hist = plt.subplots(figsize=(12,7))
                    sns.histplot(data=Ratings_df,x="Rating",bins=10,kde=True,ax=ax_hist,color="skyblue")
                    ax_hist.set_title("Distribution of Movie Ratings")
                    ax_hist.set_xlabel("IMDB Rating")
                    ax_hist.set_ylabel("Number of Movies")
                    st.pyplot(fig_hist)
                
                except Exception as e:
                    st.error(f"Error fectching or visualizing  movie count data {e}")
            else:
                st.warning("Database connection is  not active. Please  check  the connection.")

            #Query_6
            # Highlight the top-rated movie for each genre in a table
    if query_option ==  "the top-rated movie for each genre in a table" :
            st.subheader("Top Rated movie in each Genre")
            if dbconnection and dbconnection.is_connected()and engine:
                try:
                    #Sql query options to find the top rated movie in each genre
                    query_6 = """
                                    SELECT 
                                    TITLE,Rating,Genre
                                    FROM IMDB_1
                                    AS M_1
                                    WHERE Rating = (
                                        SELECT MAX(Rating)
                                        FROM IMDB_1 AS M_2
                                        WHERE M_1.Genre = M_2.Genre
                                    )
                                    ORDER BY GENRE;
                                    """
                    
                                
                    #Read SQL query result into Pandas Dataframe
                    Top_rated_movie_df = pd.read_sql (query_6,engine)

                    #Display the dataframe
                    st.dataframe(Top_rated_movie_df,use_container_width=True)

                    st.markdown("---")
                    st.subheader("Visulaization")

                    #Bar plot for toprated movie in each genre
                    fig_toprated,ax_toprated = plt.subplots (figsize=(12,7))
                    sns.barplot(x="Rating", y= "Genre", data = Top_rated_movie_df.sort_values(by = "Rating",ascending= False),ax=ax_toprated, palette='plasma', legend=False)
                    ax_toprated.set_title ("Top-Rated Movie in Each Genre")
                    ax_toprated.set_xlabel("Rating")
                    ax_toprated.set_ylabel("Genre")
                    st.pyplot(fig_toprated)
                
                
                except Exception as e:
                    st.error(f"Error fectching or visualizing  movie count data {e}")
            else:
               st.warning("Database connection is  not active. Please  check  the connection.")




        #Most Popular Genres by Voting: Identify genres with the highest total voting counts in a pie chart.
    if query_option == "Genre with highest total  voting and  counts":
            st.subheader("Genre with highest total  voting_counts")
            if dbconnection and dbconnection.is_connected()and engine:

                #Sql query options to find the top rated movie in each genre
                try:
                    query_7 = """
                                    SELECT Genre, SUM(Voting) as total_voting
                                    FROM IMDB_1
                                    GROUP BY GENRE
                                    ORDER BY total_voting DESC;
                                """
                    #Read SQL query result into Pandas Dataframe
                    Higest_totalvoting_df = pd.read_sql (query_7,engine)

                    #Display the dataframe
                    st.dataframe(Higest_totalvoting_df,use_container_width=True)

                    st.markdown("---")
                    st.subheader("Visulaization")

                    #Plotting - Pie Chart
                    st.subheader("Genre with highest total  voting_counts")
                    fig, ax = plt.subplots(figsize=(10,6))
                    ax.pie(Higest_totalvoting_df ['total_voting'],labels = Higest_totalvoting_df['Genre'], autopct= "%1.1f%%", startangle= 140)
                    ax.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle
                    st.pyplot(fig)
                except Exception as e:
                    st.error(f"Error fectching or visualizing  movie count data {e}")
            else:
               st.warning("Database connection is  not active. Please  check  the connection.")

                    

        #Duration Extremes: Use a table or card display to show the shortest and longest movies..
    if query_option =="the shortest and longest movie based on duration":
            st.subheader("The shortest and longest movie based on duration")
            if dbconnection and dbconnection.is_connected()and engine:

                #Sql query options to find the top rated movie in each genre
                try:
                    query_shortest= """
                                    SELECT TITLE,Genre,Duration
                                    FROM IMDB_1
                                    ORDER BY Duration ASC
                                    LIMIT 1;
                                """
                    
                    query_longest= """
                                    SELECT TITLE,Genre,Duration
                                    FROM IMDB_1
                                    ORDER BY Duration DESC
                                    LIMIT 1;
                                """
                #Read SQL query result into Pandas Dataframe
                    data_shortest = pd.read_sql(query_shortest, engine)
                    data_longest = pd.read_sql(query_longest, engine)

                #combain the data
                    data_combained = pd.concat([data_shortest,data_longest])
                
                #convert the duration  from min to hours
                    data_combained["Duration"] =pd.to_numeric(data_combained["Duration"],errors='coerce')/3600
                
                    #Display the MOVIES dataframe
                    st.dataframe(data_combained ,use_container_width=True)

                    st.markdown("---")
                    st.subheader("Visulaization")

                    # Plotting the combined results
                    st.subheader("The shortest and longest movie based on duration")
                    fig, ax = plt.subplots(figsize=(10,6))
                    ax.bar(data_combained["TITLE"],data_combained["Duration"],color = "skyblue")
                    ax.set_xlabel ("Duration(hours)")
                    ax.set_ylabel("Movie Name")
                    st.pyplot(fig)
                except Exception as e:
                    st.error(f"Error fectching or visualizing  movie count data {e}")
            else:
              st.warning("Database connection is  not active. Please  check  the connection.")



        #query_9

            #Average Rating Across the genre
    if query_option =='COMPARE AVERAGE RATINGS ACROSS GENERS':
                st.subheader("COMPARE AVERAGE RATINGS ACROSS GENERS")
                if dbconnection and dbconnection.is_connected()and engine:
                    #Sql query options to find the top rated movie in each genre
                    try:
                        query_9 = """
                                            SELECT Genre, AVG(Rating) as average_rating
                                            FROM IMDB_1
                                            GROUP BY Genre
                                            ORDER BY 
                                            average_rating DESC;
                                    """  

                        #Read SQL query result into Pandas Dataframe
                        Avg_rating_df = pd.read_sql (query_9,engine)

                        #Display the datframe
                        st.dataframe(Avg_rating_df,use_container_width= True)

                        st.markdown("---")
                        st.subheader("Visulaization")

                        #Plot Average Rating  across the Genre
                        st.subheader("Compare the Average Rating Across the Genre")
                        fig,ax=plt.subplots(figsize=(10,6))
                        fig, ax = plt.subplots(figsize=(10, 6))
                        heatmap_data = Avg_rating_df.pivot_table(values='average_rating', index='Genre')
                        sns.heatmap(heatmap_data, annot=True, cmap="YlGnBu", cbar=True, ax=ax)
                        ax.set_title("Average Ratings by Genre")
                        ax.set_xlabel('Average Rating')
                        ax.set_ylabel("Genre")
                        st.pyplot(fig)

                        

                    except Exception as e:
                        st.error(f"Error fectching or visualizing  movie count data {e}")
                else:
                  st.warning("Database connection is  not active. Please  check  the connection.")







        #Query 10
        #Correlation Analysis: Analyze the relationship between ratings and voting counts using a scatter plot.
    if query_option == "RELATIONSHIP BETWEEN RATINGS AND VOTING COUNTS":
            st.subheader ("RELATIONSHIP BETWEEN RATINGS AND VOTING COUNTS")
            if dbconnection and dbconnection.is_connected()and engine:
                try:
                        #sql query for find RELATIONSHIP BETWEEN RATINGS AND VOTING COUNTS
                        query_10 = """
                        SELECT Rating,Voting
                        FROM IMDB_1
                        """
                        #Read sql query into Dataframe
                        data = pd.read_sql(query_10,engine)

                        #display the datafrme
                        st.dataframe(data ,use_container_width = True)

                        st.markdown("---")
                        st.subheader("Visulaization")

                        #Plotting Scatter plot
                        st.subheader("RELATIONSHIP BETWEEN RATINGS AND VOTING COUNTS")
                        fig,ax = plt.subplots(figsize=(10,6))
                        sns.scatterplot(x="Voting",y="Rating",data = data ,ax= ax)
                        ax.set_xlabel ("Rating")
                        ax.set_ylabel ("Voting")
                        st.pyplot(fig)

                except Exception as e:
                        st.error(f"Error fectching or visualizing  movie count data {e}")
            else:
                st.warning("Database connection is  not active. Please  check  the connection.")





##Filtration 
#Fetch data from database
def load_data():
     query = "SELECT * FROM IMDB_1"
     data = pd.read_sql (query,engine)
     return data

IMDB_1 = load_data()    


if r== 'Filtration':
     st.subheader('Filter your Movie')
     with st.form(key= "Filter your Movie"):
            Genre = st.selectbox("Genre",[" ", "Action","Adventure","Animation","Sci-Fi" ])
            Duration = st.selectbox("Duration",[" ",'<= 2 hrs', '2-3 hrs', '>= 3 hrs'])
            Voting = Voting = st.selectbox("Voting", ["<=100", "100 - 250", "250 - 500", "500 - 750", "750 - 1000","1000 - 1500", "1500 - 2000", "2000 - 2500", "2500 - 3000", "3000 - 4000","4000 - 5000", "5000 - 6000", "6000 - 7000", "7000 - 8000", "8000 - 9000", "9000 - 10000", "10000 - 25000", "25000 - 50000", "50000 - 100000", "<=100000"])
            Rating = Rating = st.selectbox("Rating", ["<=2.0", "2.0 - 3.0", "3.0 - 4.0", "4.0 - 5.0", "5.0 - 6.0", "6.0 - 7.0", "7.0 - 8.0", "8.0 - 9.0", "9.0 - 10.0", "==10.0"])
            submit_button = st.form_submit_button(label="Submit")
     if submit_button:
              filtered_data =  IMDB_1.copy()
        #Apply filter based on user input
              if Genre :
                   filtered_data = filtered_data[filtered_data['Genre']== Genre]


              if Duration:
                   filtered_data["Duration"] = pd.to_numeric(filtered_data["Duration"], errors="coerce") / 3600

                   if Duration == "<= 2 hrs" :
                        filtered_data = filtered_data[filtered_data["Duration"] <= 2]
                   elif Duration == "2-3 hrs" :
                        filtered_data = filtered_data[(filtered_data["Duration"]>= 2 ) & (filtered_data["Duration"]<= 3)]

                   elif Duration == ">= 3 hrs" :
                        filtered_data = filtered_data[filtered_data["Duration"] >= 3]
              

              if Voting and "Voting" in filtered_data.columns:
                 filtered_data["Voting"] = pd.to_numeric(filtered_data["Voting"], errors="coerce")

                 if Voting == "<=100":
                   filtered_data = filtered_data[filtered_data["Voting"] <= 100]

                 elif Voting == "100 - 250":
                        filtered_data = filtered_data[(filtered_data["Voting"] > 100) & (filtered_data["Voting"] <= 250)]

                 elif Voting == "250 - 500":
                        filtered_data = filtered_data[(filtered_data["Voting"] > 250) & (filtered_data["Voting"] <= 500)]

                 elif Voting == "500 - 750":
                        filtered_data = filtered_data[(filtered_data["Voting"] > 500) & (filtered_data["Voting"] <= 750)]

                 elif Voting == "750 - 1000":
                        filtered_data = filtered_data[(filtered_data["Voting"] > 750) & (filtered_data["Voting"] <= 1000)]

                 elif Voting == "1000 - 1500":
                        filtered_data = filtered_data[(filtered_data["Voting"] > 1000) & (filtered_data["Voting"] <= 1500)]

                 elif Voting == "1500 - 2000":
                        filtered_data = filtered_data[(filtered_data["Voting"] > 1500) & (filtered_data["Voting"] <= 2000)]

                 elif Voting == "2000 - 2500":
                        filtered_data = filtered_data[(filtered_data["Voting"] > 2000) & (filtered_data["Voting"] <= 2500)]

                 elif Voting == "2500 - 3000":
                        filtered_data = filtered_data[(filtered_data["Voting"] > 2500) & (filtered_data["Voting"] <= 3000)]

                 elif Voting == "3000 - 4000":
                        filtered_data = filtered_data[(filtered_data["Voting"] > 3000) & (filtered_data["Voting"] <= 4000)]

                 elif Voting == "4000 - 5000":
                        filtered_data = filtered_data[(filtered_data["Voting"] > 4000) & (filtered_data["Voting"] <= 5000)]

                 elif Voting == "5000 - 6000":
                        filtered_data = filtered_data[(filtered_data["Voting"] > 5000) & (filtered_data["Voting"] <= 6000)]

                 elif Voting == "6000 - 7000":
                        filtered_data = filtered_data[(filtered_data["Voting"] > 6000) & (filtered_data["Voting"] <= 7000)]

                 elif Voting == "7000 - 8000":
                        filtered_data = filtered_data[(filtered_data["Voting"] > 7000) & (filtered_data["Voting"] <= 8000)]

                 elif Voting == "8000 - 9000":
                        filtered_data = filtered_data[(filtered_data["Voting"] > 8000) & (filtered_data["Voting"] <= 9000)]

                 elif Voting == "9000 - 10000":
                        filtered_data = filtered_data[(filtered_data["Voting"] > 9000) & (filtered_data["Voting"] <= 10000)]

                 elif Voting == "10000 - 25000":
                        filtered_data = filtered_data[(filtered_data["Voting"] > 10000) & (filtered_data["Voting"] <= 25000)]

                 elif Voting == "25000 - 50000":
                        filtered_data = filtered_data[(filtered_data["Voting"] > 25000) & (filtered_data["Voting"] <= 50000)]

                 elif Voting == "50000 - 100000":
                        filtered_data = filtered_data[(filtered_data["Voting"] > 50000) & (filtered_data["Voting"] <= 100000)]

                 elif Voting == "<=100000":
                        filtered_data = filtered_data[filtered_data["Voting"] <= 100000]

              else:
                     st.error("Column 'Voting' not found in the dataframe.")


              if Rating and 'Rating' in filtered_data.columns:
                if Rating == '<=2.0':
                    filtered_data = filtered_data[filtered_data['Rating'] <= 2.0]

                elif Rating == '2.0 - 3.0':
                    filtered_data = filtered_data[(filtered_data['Rating'] > 2.0) & (filtered_data['Rating'] <= 3.0)]

                elif Rating == '3.0 - 4.0':
                    filtered_data = filtered_data[(filtered_data['Rating'] > 3.0) & (filtered_data['Rating'] <= 4.0)]

                elif Rating == '4.0 - 5.0':
                    filtered_data = filtered_data[(filtered_data['Rating'] > 4.0) & (filtered_data['Rating'] <= 5.0)]

                elif Rating == '5.0 - 6.0':
                    filtered_data = filtered_data[(filtered_data['Rating'] > 5.0) & (filtered_data['Rating'] <= 6.0)]

                elif Rating == '6.0 - 7.0':
                    filtered_data = filtered_data[(filtered_data['Rating'] > 6.0) & (filtered_data['Rating'] <= 7.0)]

                elif Rating == '7.0 - 8.0':
                    filtered_data = filtered_data[(filtered_data['Rating'] > 7.0) & (filtered_data['Rating'] <= 8.0)]

                elif Rating == '8.0 - 9.0':
                    filtered_data = filtered_data[(filtered_data['Rating'] > 8.0) & (filtered_data['Rating'] <= 9.0)]

                elif Rating == '9.0 - 10.0':
                    filtered_data = filtered_data[(filtered_data['Rating'] > 9.0) & (filtered_data['Rating'] <= 10.0)]

                elif Rating == '==10.0':
                    filtered_data = filtered_data[filtered_data['Rating'] == 10.0]
              else:
                 st.error("Column 'Rating' not found in the dataframe.")

              st.dataframe(filtered_data,use_container_width=True)     

                                        
                                
                                            



                            
                            
                            



