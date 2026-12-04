import requests 
import matplotlib.pyplot as plt 

from PIL import Image 
from io import BytesIO

url = "https://api.met.no/weatherapi/geosatellite/1.4/"

params = {

 "area": "europe",
    "type": "infrared"

}

headers = {
    "User-Agent": "GeospatialProject/1.0"
}

response = requests.get(
    url, params=params, headers=headers, timeout=30
)

response.raise_for_status()

image = Image.open(BytesIO(response.content))

plt.imshow(image)
plt.title("Latest Satellite Imagery - Europe")
plt.axis("off")
plt.show()
