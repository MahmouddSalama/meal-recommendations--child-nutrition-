from flask import Flask, request, jsonify
import joblib
import pandas as pd

encoder = joblib.load('deploy\onehot_encoder.joblib')
scaler = joblib.load('deploy\standard_scaler.joblib')
knn = joblib.load('deploy\knn_model.joblib')

app = Flask(__name__)

@app.route('/recommend', methods=['POST'])
def recommend_meal():
    try:
        data = request.form

        example_input = pd.DataFrame({
            'Age': [data['Age']],
            'Weight': [data['Weight']],
            'Allergies': [data['Allergies']],
            'Activity Levels': [data['Activity_Levels']],
            'Medical Conditions': [data['Medical_Conditions']]
        })

        encoded_example = encoder.transform(example_input[['Allergies', 'Activity Levels', 'Medical Conditions']])
        encoded_example_df = pd.DataFrame(encoded_example, columns=encoder.get_feature_names_out(['Allergies', 
         'Activity Levels', 'Medical Conditions']))
        example_features = pd.concat([example_input[['Age', 'Weight']], encoded_example_df], axis=1)
        example_features[['Age', 'Weight']] = scaler.transform(example_features[['Age', 'Weight']])

        recommended_meal = knn.predict(example_features.values)

        return jsonify({
            'Recommended Meal': recommended_meal[0]
        })

    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 400

if __name__ == '__main__':
    app.run(debug=True)