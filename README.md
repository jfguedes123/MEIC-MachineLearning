# Machine Learning 25/26 - Data Mining Basketball Prediction Project

## Business Understanding

### Business Requirements
End user requirements.

- Predict the ranking of the regular season for each conference (a conference is a group of teams).
- Predict the set of teams that will change coaches.
- Predict the players who will win individual awards.

### Data Mining Goals
Internal data mining tasks to achieve end user requirements.

#### Data Preparation
- Familiarize with each attribute in the data set.
- Cleanup and integrate the 10 years of data.
- Handle missing values and outliers.

#### Coaching Change Prediction
- Identify key predictors in coaching changes (win%, payoff, qualification, ...)
- Train a classification model (to check)

#### Award Prediction
- Define target variables for the awards (?)
- Explore correlations between performance metrics and award outcomes.
- Build predictive models for awards.

#### Team Ranking Prediction
- Investigate which metrics and stats are the most relevant to predict team win-loss.
- Convert win predictions into ordered standings.
- Handle tie-break scenarios.

#### Evaluation Metrics
- Pinpoint the most relevant evaluation metrics to determine performance of the model.
- Ranking: Use of placement or rank correlation? (Spearman's rho)
- Coaching changes: Use of classification metrics? (precision, recall, F1)
- Awards: Use classification accuracy or top-k accuracy

## Data Understanding

### The Dataset

Contains data from 10 years of seasons.

**awards_players** (96 objects) - Describes awards and prizes received by players across 10 seasons

**coaches** (163 objects) - Contains details of all coaches involved in management of the teams 

**players** (894 objects) - Contains details of all players

**players_teams** (1877 objects) - Describes the performance of each player for each team they played 

**teams** (143 objects) - Performance of the teams during the seasons

**teams_post** (81 objects) - Results of each team in post-season

**series_post** (71 objects) - Describes the series' results

--------

#### awards_players
*playerID* - player identifier (categorical-nominal)

*award* - award title (categorical: might introduce some ranking as some awards are more important)

*year* - year from 1 to 10 when the award was won (discrete-ordinal)

*lgID* - ID of the league where it was won (categorical-nominal)

**Notes**:
To handle the award, it may be treated as a categorical variable, one-hot encoded.
However, we could introduce an ordinal scale manually (e.g., award_importance_score)
for analyzing award prestige or correlations!

lgID is all the same: "WNBA". **Consider dropping it**.

--------

#### coaches
*coachID* - coach identifier (categorical-nominal)

*year* - year from 1 to 10 in which the coach was in charge of the team (discrete-ordinal)

*tmID* - team identifier (categorical-nominal)

*lgID* - league identifier (categorical-nominal)

*stint* - distinguishes distinct coaching tenures mid-season (categorical although integer)

*won* - regular season wins (quantitative-discrete)

*lost* - regular season losses (quantitative-discrete)

*post_wins* - post-season playoff wins (quantitative-discrete)
"year","round","series","tmIDWinner","lgIDWinner","tmIDLoser","lgIDLoser","W","L"
1,"FR","A","CLE","WNBA","ORL","WNBA",2,1
1,"FR","B","NYL","WNBA","WAS","WNBA",2,0

*post_losses* - post-season playoff losses (quantitative-discrete)

**Notes**:
Once again it seems a good option to drop the lgID, since it is all the same.

--------

#### players
*bioID* - player identifier, can be linked with playerID in other sets (categorical-nominal)

*pos* - player position in the team (categorical-nominal)

*firstseason* - first season the player played in (discrete-ordinal)

*lastseason* - last season the player played in (discrete-ordinal)

*weight* - weight in kg of the player (quantitative)

*height* - height in cm of the player (quantitative)

*college* - primary college the player is from (categorical-nominal)

*collegeOther* - secondary college (categorical-nominal)

*birthDate* - date of birth of the player as yyyy-mm-dd (discrete-ordinal)

"year","round","series","tmIDWinner","lgIDWinner","tmIDLoser","lgIDLoser","W","L"
1,"FR","A","CLE","WNBA","ORL","WNBA",2,1
1,"FR","B","NYL","WNBA","WAS","WNBA",2,0
*deathDate* - date of death of the player as yyyy-mm-dd (discrete-ordinal)

**Notes**:
Death and birth dates are typically not used raw. Instead, we can derive something useful from it,
such as age as a quantitative value (season year - birth_year (can make up season year if not found))
or age group as a categorical ordinal ("<25", "25-30", ">30", etc.)

--------

#### teams 
*year* - same old same old

*lgID* - to be dropped

*tmID* - team identifier (categorical-nominal)

*franchID* - franchising identifier (categorical-nominal)

*confID* - conference identifier (categorical-nominal/binary)

*divID* - to be dropped
"year","round","series","tmIDWinner","lgIDWinner","tmIDLoser","lgIDLoser","W","L"
1,"FR","A","CLE","WNBA","ORL","WNBA",2,1
1,"FR","B","NYL","WNBA","WAS","WNBA",2,0

*rank* - conference rank (categorical-ordinal)

*playoff* - denotes if the team went to the playoffs or not (binary)

*seeded* - to be dropped

*firstRound* - denotes if the team won or lost in the first round of the playoff (binary)

*semis* - denotes if the team won or lost in the playoff's semis (binary)

*finals* - denotes if the team won or lost in the playoff's finals (binary)

*name* - complete team name (categorical-nominal)

*\*ORB, \*DRB, \*TRB* - to be dropped 

*d_\** - defensive statistics (quantitative-discrete)

*o_\** - offensive statistics (quantitative-discrete)

*won* - games won in the season (quantitative-discrete)

*lost* - games lost in the season (quantitative-discrete)

*GP* - games played (quantitative-discrete)

*homeW* - home games won (quantitative-discrete)

*homeL* - home games lost (quantitative-discrete)

*awayW* - away games won (quantitative-discrete)

*awayL* - away games lost (quantitative-discrete)

*confW* - games won in the conference (quantitative-discrete)

*confL* - games lost in the conference (quantitative-discrete)

*min* - minutes played ???? (quantitative-discrete)

*attend* - people attending the games (quantitative-discrete)

*arena* - home arena of the team ??? (qualitative-nominal)

#### teams_players

*playerID* - player identifier (categorical-nominal)

*year* - year in which the player played for the team (discrete-ordinal)

*stint* - to be dropped

*tmID* - team identifier (categorical-nominal)

*lgID* - league identifiar (categorical-nominal)

*GP* - games played (quantitative-discrete)

*GS* - games started (quantitative-discrete)

*minutes* - minutes played (quantitative-discrete)

*points* - points scored for the team (quantitative-discrete)

*oRebounds* - offensive rebounds (quantitative-discrete)

*dRebounds* - defensive rebounds (quantitative-discrete)

*rebounds* - total rebounds (quantitative-discrete)

*assists, steals, blocks, turnovers* (quantitative-discrete)

*PF* - personal fouls (quantitative-discrete)

*fgAttempted, fgMade, ftAttempted, ftMade* - field goals and free throws stats (quantitative-discrete) 

*threeAttempted, threeMade* - three pointers stats (quantitative-discrete)

*dq* - dequalifications (quantitative-discrete)

*post\** - post season equivalent stats

**Notes**: 
lgID all the same once again.

#### teams_post

*year* - year in question for post season team stats (discrete-ordinal)

*tmID* - team identifier (qualitative-nominal)

*lgID* - league identifier (qualitative-nominal)

*W* - wins (quantitative-discrete)

*L* - losses (quantitative-discrete)

#### series_post

*year* - year in question for the post season series (discrete-ordinal)

*round* - whether it refers to the first round, conference finals or finals (categorical)

*series* - series bracket (categorical)

*tmIDWinner* - id of the winning team (categorical-nominal)

*tmIDLoser* - id of the losing team (categorical-nominal)

*W* - wins by the winner in that series (quantitative-discrete)

*L* - wins by the loser in that series (quantitative-discrete)
