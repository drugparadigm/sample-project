# ML/DL Inference as a Dockerized REST API
### Instruction to follow

* Add the files/folders required only for inference in src directory
* api.py should only contain handling of missing inputs, calling of main inference function.
* Add the model checkpoints in src/checkpoints dir
* If the code downloads any pre-trained models, please let us know.
* If your inputs are strings:
    * Use request.form to get the inputs (which also includes reqId) and access them the same way in the main inference function.
        For example: reqId=request.form.get('reqId')
* If your inputs are files:
    * Use request.files to get the file inputs and request.form to get the reqId.
    * Create a directory named reqId in src/data/input and dump the inputs in this folder.
    * To access the inputs from the main inference function use the reqId.

* If the inference is a success, then delete the input files and also the intermediate files created during the inference (if any).
* If the inference is a failure, then:
    * For strings: 
        * Store the inputs in a {reqId}_log.json file in src/data/input directory.
        * Add a key named error and write the reason for the failure (Error) in the json file.

    * For files: Do not delete the files and create a log file and write the reason for the failure (Error) in it.

### Environment

* Make sure the environment.yaml file contains packages required only for inference.
* Add the packages that are hard to install with the installation commands in additional-softwares.sh
* Rename the filenames and environment names in Dockerfile.

### Exception handling

* Raise all the possible Exceptions and catch them in api.py
* Raise the Exceptions so the users should be able to understand the error and rectify it 


* Run api.py with the above changes:
```
gunicorn api:app -b 0.0.0.0:5000 --workers=1 --threads=5  --access-logfile -
```

* If there are no errors then create a docker image with the command:
```
    docker build -t <image-name> .
```
* Run the image with:
```
    docker run -p 5000:5000 <image-name> (If your PC has no GPU)

    docker run --gpus all -p 5000:5000 <image-name> (If your PC has GPU)
```

### Testing

#### Test the /hi endpoint
* Use Python’s requests library to send an HTTP POST (with an empty JSON body) to your service and print the result:
```
import requests
from requests.structures import CaseInsensitiveDict

url = "http://localhost:5000/health/hi"

headers = CaseInsensitiveDict()
headers["Accept"] = "application/json"
headers["Content-Type"] = "application/json"
headers["Content-Length"] = "0"


resp = requests.post(url, headers=headers)
print(resp)
# Print status, headers and pretty-printed JSON body
print("Status code:", resp.status_code)
print("Headers:", resp.headers)
print("Body:",resp.text)
#print(json.dumps(resp.json(), indent=2)) #uncomment if it is a json response
```
#### Test the /score endpoint
```
import requests

url = "http://0.0.0.0:5000/score"  
data = {
    <Please provide the required input format for the API request body.Include reqId.>
}

# Send as multipart/form-data
response = requests.post(url, data=data)

print(response.text)

```
 
