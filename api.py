
from flask import Flask,request, Response,jsonify
import subprocess
from datetime import datetime
import json
import traceback
import os
import shutil
from src.data import main  # Replace with your inference function 
app = Flask(__name__)

UPLOAD_FOLDER = 'src/data/input'  # Folder where files will be uploaded
@app.route('/score', methods=['POST'])
def score() -> Response:
    reqId=None
    error_message = None
    success=False

    try:

        ## If your inputs are strings

        data = request.form

        reqId = request.form.get('reqId')

        required_fields=['reqId','field1', 'field2', 'field3']  # Do not remove reqId and replace with your actual request body names

        missing_fields = [field for field in required_fields if field not in request.form]

        if missing_fields:
            success=True
            raise ValueError(f"Missing fields in form data: {', '.join(missing_fields)}")
        
        

        
        ## If your inputs also includes files, you can use the below code

        reqId = request.form.get('reqId')

        data = request.files
        if 'reqId' not in request.form:
            success=True
            raise ValueError ("Missing reqId in form data")

        values=['file1', 'file2', 'file3']  # Replace with your actual file names
        for value in values:
            if value not in data:
                success=True
                raise ValueError (f"Missing {value}")
        
        # Create a json object to store file names to access the files for inference

        input_folder = os.path.join(UPLOAD_FOLDER, reqId)
        os.makedirs(input_folder, exist_ok=True)

        for value in values:
            file = request.files[value]
            if file: 
                file_path = os.path.join(input_folder , file.filename)
                file.save(file_path)
            
        result=main() 
        if result is not None:
            success=True

        return jsonify({"message": "Inference completed successfully", "output": result}), 200

    except ValueError as e:
        traceback.print_exc()
        error_message = str(e)
        return jsonify({"message":"Inference failed","error": f"{e}"}), 500

    except Exception as e:
        traceback.print_exc()
        error_message = str(e)
        return jsonify({"message":"Inference failed","error": f"{e}"}), 500
    
    finally:
        if reqId and success:
            input_folder = os.path.join(UPLOAD_FOLDER, reqId)
            if os.path.exists(input_folder):
                shutil.rmtree(input_folder)
        if not success:
            log_file=f"src/data/input/{reqId}/error.json"
            if not request.files:
                inputs=request.form.to_dict()
            with open(log_file, "w") as f:
                if inputs:
                    json.dump({"error": error_message, "inputs": inputs}, f)
                else:
                    json.dump({"error": error_message}, f)
    

@app.route('/health/<sample>', methods=['GET'])
def samplescore(sample) -> Response:
 
    if sample == "hi":
        date=datetime.now().strftime("%H:%M:%S")
        return f"Hello {date}"
    else:
        return jsonify({'error':"Unauthorized access"})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000,debug=True)
