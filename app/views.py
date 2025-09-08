import os 
import cv2
from app.face_recognition import faceRecognitionPipeline 
from flask import render_template , request
import matplotlib.image as matimg

Upload_Folder ='X:/Face Recognition with openCV and flask/04 - FRP_Integrating_HTML_Model_to_Flask_App/Flask_App/static/upload'
def index():
    return render_template('index.html')

def app():
    return render_template('app.html')

def gender_app():
    if request.method == 'POST':
        f = request.files['image_name']
        filename=f.filename
        # save our image in upload folder
        path = os.path.join(Upload_Folder , filename)
        f.save(path) # save image into upload folder
        # get predictions
        pred_image,prediction= faceRecognitionPipeline(path)
        pred_filename='prediction_image.jpg'
        cv2.imwrite(f'X:/Face Recognition with openCV and flask/04 - FRP_Integrating_HTML_Model_to_Flask_App/Flask_App/static/predict/{pred_filename}',pred_image)
        # generate report 
        report = []
        for i,obj in enumerate(prediction):
            gray_image = obj['roi'] # grayscale image (array)
            eigen_image = obj['eig_img'].reshape(100,100) # eigen image (array)
            gender_name=obj['prediction_name'] # name
            score = round(obj['score']*100,2) # probability score
            #save grayscale and eigen in predict folder
            gray_image_name=f'roi_{i}.jpg'
            eigen_image_name=f'eigen_{i}.jpg'
            matimg.imsave(f'X:/Face Recognition with openCV and flask/04 - FRP_Integrating_HTML_Model_to_Flask_App/Flask_App/static/predict/{gray_image_name}' , gray_image,cmap='gray')
            matimg.imsave(f'X:/Face Recognition with openCV and flask/04 - FRP_Integrating_HTML_Model_to_Flask_App/Flask_App/static/predict/{eigen_image_name}',eigen_image ,cmap='gray')
            # save report
            report.append([
                gray_image_name,
                eigen_image_name,
                gender_name,
                score
            ])
        return render_template('gender.html', context=True , report=report) # POST request
    return render_template('gender.html', context=False) # Get request