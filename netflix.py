import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
data = pd.read_csv('netflix_data.csv')
df = pd.DataFrame(data)

#Found the missing values in the dataset
missing_values = df.isnull().sum()
print(missing_values)

#data cleaning
df['director'] = df['director'].fillna('Unknown')
df['cast'] = df['cast'].fillna('Unknown')
df['country'] = df['country'].fillna('Unknown')
df['description'] = df['description'].fillna('No description available')

df = df.dropna(subset=['date_added', 'release_year', 'rating', 'duration', 'listed_in'])

#Bar Plot Movies vs TV Shows
x = ['Movies', 'TV Shows']
types = df['type'].value_counts()
y = [types['Movie'], types['TV Show']]
plt.bar(x, y,color=['blue', 'orange'])
plt.xlabel('Content Type')
plt.ylabel('Number of Content')
plt.yticks(np.arange(0, max(y) + 1000, 250))
plt.ylim(0, max(y) + 1000)
plt.title('Distribution of Movies and TV Shows')
plt.grid(color='gray', linestyle='--', alpha=0.5)
plt.savefig('movies_vs_tvshows.png', dpi=300, bbox_inches='tight')
plt.show()

#pie plot for content rating
rating_counts = df['rating'].value_counts()
plt.pie(rating_counts.values, labels=rating_counts.index, autopct='%1.1f%%')
plt.title('Distribution of Content Ratings')
plt.savefig('content_ratings.png', dpi=300, bbox_inches='tight')
plt.show()


#line plot of number of releases changed over the years
release_year_counts = df['release_year'].value_counts().sort_index()
plt.plot(release_year_counts.index, release_year_counts.values, marker='o')
plt.xlabel('Release Year')
plt.ylabel('Number of Releases')
plt.yticks(np.arange(min(release_year_counts.values)-10, max(release_year_counts.values) + 10, 10))
plt.title('Number of Releases Over the Years')
plt.grid(color='gray', linestyle='--', alpha=0.5)
plt.savefig('releases_over_years.png', dpi=300, bbox_inches='tight')
plt.show()


#plot histogram of movie durations
movie_durations = df[df['type'] == 'Movie']['duration'].str.replace(' min', '').astype(float)
plt.hist(movie_durations,bins=20, color='green', edgecolor='black')
plt.xlabel('Duration (minutes)')
plt.ylabel('Number of Movies')
plt.title('Distribution of Movie Durations')
plt.grid(color='gray', linestyle='--', alpha=0.5)
plt.savefig('movie_durations.png', dpi=300, bbox_inches='tight')
plt.show()


#scatter plot of release year vs number of shows
release_year_counts = df['release_year'].value_counts().sort_index()
plt.scatter(release_year_counts.index, release_year_counts.values)
plt.xlabel('Release Year')
plt.ylabel('Number of Shows')
plt.title('Release Year vs Number of Shows')
plt.grid(color='gray', linestyle='--', alpha=0.5)
plt.savefig('release_year_vs_shows.png', dpi=300, bbox_inches='tight')
plt.show()


#top 10 contries with highest number of shows
country_counts = df['country'].value_counts().sort_values(ascending=False).head(10)
plt.barh(country_counts.index,country_counts.values, color=['purple', 'blue', 'green', 'orange', 'red', 'cyan', 'magenta', 'yellow', 'brown', 'pink'])
plt.xlabel('Number of Shows')
plt.ylabel('Country')
plt.title('Top 10 Countries with Highest Number of Shows')
plt.grid(color='gray', linestyle='--', alpha=0.5)
plt.savefig('top_10_countries.png', dpi=300, bbox_inches='tight')
plt.show()


#subplots of movies vs tv shows by year
fig, ax = plt.subplots(1, 2, figsize=(12, 5))
movies = df[df['type'] == 'Movie']['release_year'].value_counts().sort_index()
tvShows = df[df['type'] == 'TV Show']['release_year'].value_counts().sort_index()
print(movies)
print(tvShows)
ax[0].plot(movies.index,movies.values,label='Movies',color='blue',marker='o')
ax[0].set_title('Movies Per Year')
ax[0].grid(color='gray',linestyle='--',alpha=0.5)
ax[0].set_xlabel('Year')
ax[0].set_ylabel('Number of Movies')


ax[1].plot(tvShows.index,tvShows.values,label='TV Shows',color='red',marker='*')
ax[1].set_title('TV Shows Per Year')
ax[1].grid(color='gray',linestyle='--',alpha=0.5)
ax[1].set_xlabel('Year')
ax[1].set_ylabel('Number of TV Shows')

plt.savefig('Movies_vs_TV_Shows_per_year.png',dpi=300,bbox_inches='tight')
plt.show()
