import requests
from datetime import datetime
import db
from bs4 import BeautifulSoup
import time

rurl = "https://24h.pchome.com.tw/prod/"

codes = [
    'QFAINO-A9008GS55', 'QFAINO-A9008GRY6', 'DBCP5W-A900ITL9F', 'QFAINO-A9008GRZC',"QFAINO-A9008GS7O", 'DBCP5W-A900ICAU1', 'QFAINO-A9008GS0Y',
    'QFAINO-A9008GS4R', 'DBCY7M-A900ITVHG', 'QFAINO-A9008GSFX', 'DBCY7J-A900IW9PE', 'QFAINO-A9008GS2N', 'DBCY7J-A900IWRZX',
    'QFAINO-A9008GS4I','DBCP5W-A900IW9FJ', 'QFAINO-A9008GS2X', 'QFAINO-A9008GRZO', 'QFAINO-A9008GSDW', 'DBCP5W-A900I8GOM','DBCP64-B900FMHKH'
]

urls = [f"{rurl}{code}" for code in codes]


header = {
'user-agent':
'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36',
'cookie':
'_fbp=fb.3.1752911887331.939752998; JSESSIONID=2E4BE91B4EB422BB6F34B7EA70036716-m1.a1-shop12; wshop=wshop_web_a_12; TN=undefined; CN=undefined; CM=undefined; bid=dd4857f289e85495289041c2f0ed2fe3; isBI=1; _gcl_au=1.1.1534384177.1752911885; _ga=GA1.1.1428265805.1752911885; _edvid=1a0c0800-6476-11f0-a584-9b22e88c367f; _eds=1752911885; _ga_BKEC67VMMG=GS2.1.s1752911884$o1$g0$t1752911885$j59$l0$h0; __rtbh.uid=%7B%22eventType%22%3A%22uid%22%2C%22id%22%3A%22unknown%22%2C%22expiryDate%22%3A%222026-07-19T07%3A58%3A05.913Z%22%7D; __rtbh.lid=%7B%22eventType%22%3A%22lid%22%2C%22id%22%3A%22GSsAb7yxfxaSQR07dUuE%22%2C%22expiryDate%22%3A%222026-07-19T07%3A58%3A05.914Z%22%7D; appier_utmz=%7B%7D; _atrk_siteuid=BLK8z1mrbm0zBUq2; _atrk_ssid=dmLaz-H07xAo0VwLbPhpOX; appier_pv_counterERlDyPL9yO7gfOb=0; appier_page_isView_ERlDyPL9yO7gfOb=a60e71773f67cf8fa65533fd78f2c2d28db7eac7c946960f89f50d4880de01fd; appier_pv_counterc7279b5af7b77d1=0; appier_page_isView_c7279b5af7b77d1=a60e71773f67cf8fa65533fd78f2c2d28db7eac7c946960f89f50d4880de01fd; appier_random_unique_id_Conversion_36db=B6BcWNP5oCuE91p85KBSWY; MobileGoodsHistory=%5B%7B%22goodsCode%22%3A%223814952%22%2C%22timestamp%22%3A1752911885651%7D%5D; _atrk_sessidx=4; cto_bundle=21Ozll9ENldlSDUlMkZWd2llazJyM3puQ1Nqc2RZdTJJTjZ3QjZZRGtvU2FXaXhTd1kxVnV2MEJmanprUmJVYWJkajlGWDhUQW9hNzlKJTJGMjdjOU45R0Vnak8zazZCa3Z6TmxhUGZ1d3BXYlZFbkQ0enlqUnd0eWF0M2dPVHJTQmloc1pzMkZuVk5ZS21pa2dVZUVBZGM5a1VTcHpmTXhOUHVFWm16bWJqTVhlc3p5VGYwJTNE; _mwa_uniVisitorInfo=1752911887462585739.1752911887462.1.1752911887463; _mwa_uniCampaignInfo=1752911887463748382.1752911887463; _mwa_uniSessionInfo=1752911887463959210.1752911887463.3.1752911892807; _vid=ca132690b4f09bd683a1fe23f7d9558a11098d0f435b4a304bd5c51247d2bd4da0bc913837cc07ee4ddede366e61d4dc72b3ccb4d0fa6293fe6880da7c0a2c5b3931708e8ba79ca9b98e1dd93907c1961d90c7834124dc5a0de61a339940f5a1'
    }
    

cursor = db.mydb.cursor()

for url in urls:
    mo = requests.get(url,headers=header)
    mo.encoding = 'utf-8'
    mo = mo.text
    soup = BeautifulSoup(mo,'html.parser')

    #name = soup.find('h1',class_='o-prodMainName__grayDarkest o-prodMainName__grayDarkest--l700').text
    #name = soup.find('h1',class_='o-prodMainName__grayDarkest o-prodMainName__grayDarkest--l700')
    name = soup.find(class_='o-prodMainName o-prodMainName--prodNick')
    if name:
        name = name.text
    else:
        print(url,"notfind")
    photo = soup.find('div',class_="c-radiusPhotoImage__img")
    if photo:
        photo = photo.find('img')['src']
    else:
        print(url,"notfind")

    p = soup.find(class_='o-prodPrice__priceBox')
    if p:
        p = p.text.split('$')
        print(p)
    else:
        print(url,"notfind")

    ap = [item.replace(',','') for item in p if item] #將List裡的空串列去掉
    
    tp = int(ap[0])#現價
    sp = int(ap[1])#原價
    np = None
    
    print(tp,sp)
    today = datetime.today()
    c_date = today.strftime('%Y-%m-%d')
    
    sql = "insert into vs(platform,name,photo,s_price,t_price,n_price,date) values('PChome','{}','{}','{}','{}','{}','{}')".format(name,photo,sp,tp,np,c_date)                   
    cursor.execute(sql)
    db.mydb.commit()
    time.sleep(3)

    
db.mydb.close()
    