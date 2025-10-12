import csv
import requests
from bs4 import BeautifulSoup

url = 'https://vru.ac.ir/academic_staff'
headers = {'User-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'}
response = requests.get(url, headers=headers, timeout=10)
print(response.status_code)

soup = BeautifulSoup(response.text, 'html.parser')
links = soup.find_all('li', class_= 'col-12 text-center')
faculty_list = []

for link in links:
    sub_link = link.find('a')
    subject = sub_link['href']
    faculty_dict = {}
    faculty_dict['href'] = subject
    faculty_list.append(faculty_dict)

result = []

for faculty in faculty_list:
    faculty_response = requests.get(faculty['href'], headers=headers)
    faculty_soup = BeautifulSoup(faculty_response.text, 'html.parser')
    names = faculty_soup.find_all('h6', class_= "uabb-post-heading uabb-blog-post-section")
    jobs = faculty_soup.find_all('span', class_="uabb-job-label")
    
    for name in names:
        target_name = name.text.strip()
        for job in jobs:
            if 'علمی' in job.text:
                target_job = job.text.strip()
        result.append({'name': target_name, 'job': target_job})
     
        
with open('faculty_vru.csv', 'w', encoding='utf-8-sig', newline='') as file:
    csv_writer = csv.DictWriter(f=file, fieldnames=['name','job'])
    csv_writer.writeheader()
    csv_writer.writerows(result)