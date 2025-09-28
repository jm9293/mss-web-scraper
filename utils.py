from urllib.parse import urlencode

# keyword는 검색어, keyword_type은 검색어 유형, gf 는 남자 = M , 여자 = F
def musinsa_search_url(keyword: str, keyword_type: str = "keyword", gf: str = "A") -> str:
    base = "https://www.musinsa.com/search/goods"
    params = {
        "keyword": keyword.strip(),
        "keywordType": keyword_type,
        "gf": gf,
    }
    return f"{base}?{urlencode(params)}"  # 공백은 +, 한글은 % 인코딩

def extract_goods_info(data: dict) -> dict:
    """무신사 상품 JSON에서 주요 정보만 추출"""
    return {
        "goodsNo": data.get("goodsNo"),
        "name": data.get("goodsNm"),
        "nameEng": data.get("goodsNmEng"),
        "styleNo": data.get("styleNo"),
        "brand": {
            "name": data.get("brandInfo", {}).get("brandName"),
            "englishName": data.get("brandInfo", {}).get("brandEnglishName"),
            "nation": data.get("brandInfo", {}).get("brandNationName"),
            "logo": data.get("brandInfo", {}).get("brandLogoImage"),
        },
        "price": {
            "normal": data.get("goodsPrice", {}).get("normalPrice"),
            "sale": data.get("goodsPrice", {}).get("salePrice"),
            "discountRate": data.get("goodsPrice", {}).get("discountRate"),
        },
        "thumbnail": data.get("thumbnailImageUrl"),
        "category": {
            "depth1": data.get("category", {}).get("categoryDepth1Name"),
            "depth2": data.get("category", {}).get("categoryDepth2Name"),
            "depth3": data.get("category", {}).get("categoryDepth3Name"),
        },
        "baseCategoryPath": data.get("baseCategoryFullPath"),
        "review": {
            "totalCount": data.get("goodsReview", {}).get("totalCount"),
            "score": data.get("goodsReview", {}).get("satisfactionScore"),
        },
        "delivery": {
            "expectedDate": (data.get("deliveryExpectedArrival") or [{}])[0].get("expectedDate"),
        },
        "isOutOfStock": data.get("isOutOfStock"),
        "isLimitedQuantity": data.get("isLimitedQuantity"),
        "sex": data.get("sex"),
        "mainImages": [img["imageUrl"] for img in data.get("goodsImages", []) if img.get("repYn")],
    }