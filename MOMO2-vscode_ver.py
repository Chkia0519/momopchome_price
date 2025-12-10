import requests
from datetime import datetime
import db
from bs4 import BeautifulSoup

# ====== 設定商品網址清單 ======
moU='https://www.momoshop.com.tw/goods/GoodsDetail.jsp?i_code='
urls = {
    "3814952":'3kg五花肉丁',"3794578":"3kg五花肉","3794518":"3kg五花肉片",
    '3792115':'3kg小排肉',"3794528":'3kg中排肉','9933356':'3kg小排肉+3kg中排肉',
    '3792098':'3kg豬腱肉','2215505':'3kg調味里肌豬排',"2924889":"3kg調味里肌豬排x2箱",
    "3792101":"3kg精製絞肉","9933357":"3kg豬絞肉+3kg精緻絞肉","3792116":"3kg大骨",
    "3792100":"3kg豬龍骨","3792114":"3kg前腿肉絲","4906900":"1kg雪花肉x1包",
    "4906897":"1kg雪花肉x3包","7742154":"1kg雪花肉x6包",
    "2025217":"豬小排肉x4盒","3794539":"3kg梅花肉片",
    "14084488":"果寡糖x12瓶"
}
headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64"
        ") "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0 Safari/537.36"
    )
}

# else:
#     wb = Workbook()
#     ws = wb.active
#     ws.append(["抓取資料時間", '折扣活動日期','折扣案型', "商品名稱",'市售價','促銷價', "折扣後價格","商品網址"])

cursor = db.mydb.cursor()

for code,name in urls.items():
    url = moU + code
    r = requests.get(url,headers=headers,timeout=10)
    r.raise_for_status()
    soup = BeautifulSoup(r.text,'lxml')
    hit = soup.find(class_='txtArea')

    if hit != None:
        #name = soup.find(id='osmGoodsName').text.strip()
        photo = soup.find('div',class_='prdwarp').find('img',class_='jqzoom')['src']
        
        ap = soup.find(class_="prdPrice")
        
        allp = ap.find_all('del',class_="seoPrice")
        if len(allp) == 1:
            sp = int(ap.find_all('del',class_="seoPrice")[0].text.replace(',', ''))
            np = None
            tp = int(ap.find('span',class_="seoPrice").text.replace(',', ''))
            today = datetime.today()
            c_date = today.strftime('%Y-%m-%d')
            sql = "insert into vs(platform,name,photo,s_price,t_price,n_price,date) values('MOMO','{}','{}','{}','{}','{}','{}')".format(name,photo,sp,tp,np,c_date)                   
            cursor.execute(sql)
            db.mydb.commit()
        else:
            sp = int(ap.find_all('del',class_="seoPrice")[0].text.replace(',', ''))
            tp = int(ap.find_all('del',class_="seoPrice")[1].text.replace(',', ''))
            np = int(ap.find('span',class_="seoPrice").text.replace(',', ''))
            today = datetime.today()
            c_date = today.strftime('%Y-%m-%d')
            sql = "insert into vs(platform,name,photo,s_price,t_price,n_price,date) values('MOMO','{}','{}','{}','{}','{}','{}')".format(name,photo,sp,tp,np,c_date)                   
            cursor.execute(sql)
            db.mydb.commit()
    else:
        print(name,'已售完')
        
    

db.mydb.close()
    
    