# Cohort Size Guard

Group rows by selected attributes and list row indices belonging to groups smaller than k. This checks only the specified grouping, without guaranteeing anonymity.

Use synthetic or approved local data. Keep real logs, identifiers and credentials out of version control. This is a focused review aid, and its results require human verification.

## Run locally

Use Python 3.11 or newer. All dependencies are in the standard library.

~~~sh
python main.py
python main.py example.json
python test_main.py
~~~

Copy the sample to a file outside this repository to try your own values. Pass its path to the program or use `python main.py -` to read JSON from standard input. The program writes its result to standard output. It makes no network calls.

## Example input

~~~json
{
  "keys": [
    "city"
  ],
  "k": 2,
  "rows": [
    {
      "city": "L"
    },
    {
      "city": "B"
    },
    {
      "city": "L"
    }
  ]
}
~~~

## Expected output

~~~json
{
  "small_rows": [
    1
  ],
  "minimum": 1
}
~~~

## Second case

For this input

~~~json
{
  "keys": [
    "age"
  ],
  "k": 2,
  "rows": [
    {
      "age": 20
    },
    {
      "age": 20
    }
  ]
}
~~~

the result is

~~~json
{
  "small_rows": [],
  "minimum": 2
}
~~~

## Reuse

Import `analyze` from `main.py` to call the same logic on a decoded JSON value. Match the field names, types and units in the examples. The tests check both cases above. The examples use illustrative data.
