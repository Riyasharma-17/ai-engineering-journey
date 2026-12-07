# Student API — Request to Response Flow

## 1. Project Overview

I built a Student API using **FastAPI** that allows clients to create and retrieve student records.

The API supports:

- `POST /students` — Create a new student.
- `GET /students/{student_id}` — Retrieve student details.
- `404 Not Found` — When the requested student doesn't exist.
- `422 Unprocessable Entity` — When the incoming data fails validation.

---

## 2. How Does the Request → Server → Response Journey Work?

Suppose a client sends a POST request to `/students` with the following JSON:

```json
{
    "name": "Riya",
    "age": 20
}
```

### Step 1: Client Sends a Request

The client sends a POST request to `/students` containing the student's name and age in JSON format.

### Step 2: FastAPI Receives the Request

FastAPI receives the HTTP request and routes it to the function registered using the `@app.post("/students")` decorator.

### Step 3: Request Validation

Before executing the function, FastAPI uses our Pydantic `Student` model to validate the incoming data.

For example:

- `name` should be a string.
- `age` should be an integer.

If the incoming data is invalid, FastAPI automatically returns a `422 Unprocessable Entity` validation error.

### Step 4: Server Processes the Request

If the data is valid, our Python function executes.

- It generates student ID `101`.
- It stores the student's details in a Python dictionary.
- It prepares the student details to be returned.

### Step 5: Server Sends the Response

The function returns the student details.

FastAPI converts the Python dictionary into JSON and sends it back to the client with HTTP status code `201 Created`.

Example response:

```json
{
    "id": 101,
    "name": "Riya",
    "age": 20
}
```

Similarly, for GET requests, the API retrieves student details using the student ID.

If the requested ID doesn't exist, we raise an `HTTPException` with status code `404 Not Found`.

---

## 3. Complete Request Flow — Visual Representation

```text
       CLIENT
          |
          | POST /students
          | JSON: name, age
          |
          v
       FASTAPI
          |
          | Receives and routes request
          |
          v
       PYDANTIC
          |
          | Validates incoming data
          |
          v
    PYTHON FUNCTION
          |
          | Generates ID = 101
          | Stores student details
          |
          v
       RESPONSE
          |
          | JSON response
          | HTTP 201 Created
          |
          v
        CLIENT
```

---

## 4. Five Important Concepts to Remember

| Concept | What it does |
|---|---|
| FastAPI | Handles API requests and responses. |
| Uvicorn | Runs our application as an ASGI server. |
| Pydantic | Validates incoming request data. |
| Dictionary | Temporarily stores student records. |
| HTTPException | Handles errors like 404 Not Found. |

---

## 5. Important HTTP Status Codes

| Status Code | Meaning | When it occurs |
|---|---|---|
| 200 | OK | Student retrieved successfully. |
| 201 | Created | Student created successfully. |
| 404 | Not Found | Requested student doesn't exist. |
| 422 | Unprocessable Entity | Request data fails validation. |

---

## 6. Interview Questions — Self Revision

**Q1. Why did you use Pydantic's BaseModel?**

To validate incoming request data and ensure that fields have the expected data types.

**Q2. What is the role of Uvicorn?**

Uvicorn runs our FastAPI application as an ASGI server and handles incoming HTTP connections.

**Q3. Why did you use a Python dictionary?**

To temporarily store student records in memory without setting up a database.

**Q4. Why did you use HTTPException?**

To return appropriate HTTP error responses, such as 404 when a student doesn't exist.

**Q5. What happens if the client sends an invalid age?**

Pydantic validation fails, and FastAPI automatically returns a 422 validation error.

**Q6. What happens when the server restarts?**

The student records stored in our dictionary disappear because the dictionary exists only in application memory.

---

## 7. Interview Explanation — Practice Speaking

"I built a Student API using FastAPI that allows clients to create and retrieve student records.

When a client sends a POST request with student details, FastAPI receives the request and routes it to the appropriate endpoint.

Before executing the function, Pydantic validates the incoming data based on our Student model.

If the data is valid, the function generates a student ID, stores the details in a Python dictionary, and returns the student information.

FastAPI then converts the returned Python data into JSON and sends it back with a 201 Created status code.

For retrieving student details, I implemented a GET endpoint. If the requested student ID doesn't exist, the API returns a 404 Not Found error."

---

## 8. Key Takeaway

**Remember the complete flow:**

Client → FastAPI → Pydantic Validation → Python Function → Response

Don't just memorise the code. Understand what happens at each stage of the request lifecycle.

**Project:** Student API  
**Framework:** FastAPI  
**Language:** Python  
**Storage:** In-memory Python dictionary