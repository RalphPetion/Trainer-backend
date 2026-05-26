from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import conn,cursor
import userinfo
import ai



#instance of fastapi
app = FastAPI()

# Allow  frontend to talk to your backend safely
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allows any local origin port to hit the endpoints
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


#path 
#http://127.0.0.1:8000
@app.get("/")
def root():
    return {"Backend created hooray!"}


#endpoint to recieve metrics from user
@app.post("/metrics")
#function that executes for metrics endpoint
#metrics is instance of metrics class
def Recieve_Metrics(metrics: userinfo.UserMetrics):
    #checking to see if backend sucefully got data from web
    print("recieved metrics",{metrics})

    #saving data gotten from user metrics into the user table
    #question marks are placeholder & for security
    #the metrics.x are what will fill in those question marks
    cursor.execute("""
    INSERT INTO USERS(height,weight,age)
    VALUES(?,?,?,?)
    """
    (
    metrics.height,
    metrics.weight,
    metrics.age
    ))
    #save database changes to database.db file
    conn.commit()

    #currently just returning a message
    #will later be used to pass data into ai prompt generator 
    return{
        "status": "success",
        "message": "metrics recieved and saved successfully"
    }

@app.post("/goal-details")
def GetGoalDetails(details: userinfo.GoalDetails,user_id: int):

    #convert python list of enums into plan comma seperated string
    MusclesString = ", ".join([muscle.value for muscle in details.Priority])

    #save information into database
    cursor.execute("""
    INSERT INTO GoalGetails(user_id,prioritized_muscles,target_fat_lose)
    VALUES(?,?,?)""", (user_id,MusclesString,details.TargetFatLoss))

    conn.commit()

    #getting a user's metrics from the database to give to the ai
    cursor.execute("SELECT height,weight,age FROM users WHERE id = ?"
    (user_id,))
    #grabs a singular row from database. meant to be the one that matches the id
    UserRow = cursor.fetchone()

    #if not UserRow:
        #raise HTTPException(status_code=404, detail="User metrics not found")
    h, w, a, g = UserRow

    #passing user's metrics to the function in ai file
    AIPlan = ai.generate_fitness_plan(
        height =h,
        weight =w,
        age =a,
        goal =g,
        muscles=MusclesString,
        fat_loss = details.TargetFatLoss
    )

    #plan returned should now match my userinfo classes
    #fastapi will automatically structure it into json data
    return{
        "status": "success",
        "message": "Goal details retrieved and ready for ai",
        "data": AIPlan
    }



#used to get data from database and display to frontend
@app.get("/users")
#function that runs for this endpoint/path
def GetUsers():

    #get all rowsand column form users table
    #basically gets each user and their data
    cursor.execute("SELECT * FROM users")
    #store query results into a python list "users"
    #should look like this in list:
    #[(1,180,175,20,"build muscle")]
    users =cursor.fetchall()

    #send data to front end
    return{
        "users":users
    }

