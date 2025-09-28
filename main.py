from selenium import webdriver

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils import musinsa_search_url, extract_goods_info

def main ():
    kw = input("검색어를 입력하세요: ")
    driver = webdriver.Chrome()

    # 검색 URL 만들어서 접속
    driver.get(musinsa_search_url(kw))

    # 동적 요소 렌더링 기다리기
    WebDriverWait(driver, 15).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, 'a[data-section-name="goods_list"]'))
    )

    # 상품리스트 URL 목록 가져오기 (아마 동적으로 현재 뷰포트의 50개정도만 렌더링하는 것으로 추측)
    links = driver.execute_script("""
    return Array.from(document.querySelectorAll('a[data-section-name="goods_list"]'))
        .map(a => a.href)
        .filter(Boolean);
""")

    # URL 목록을 돌려 스크랩하기
    for link in links:
        mss_scrap_data = scrape_goods(driver, link, 15)
        print(mss_scrap_data)

    driver.quit()

# 링크를 받아서 상품 데이터를 뽑아 표시하는 함수
def scrape_goods(driver, url: str, timeout: int = 15):
    driver.get(url)

    # 구매하기 버튼 렌더링 기다리기 (스켈레톤 종료시점 확인)
    WebDriverWait(driver, timeout).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, 'button[data-button-id*="2depth_buy_btn"]'))
    )

    mss_json = driver.execute_script("""
    return window.__MSS__.product.state || {};
""")

    return extract_goods_info(mss_json)


if __name__ == "__main__":
    main()