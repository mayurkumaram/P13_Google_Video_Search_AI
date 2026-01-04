from pages.feature_page import FeaturePage

def test_p13_google_video_search_ai(page):
    feature = FeaturePage(page)
    feature.open('https://www.google.com/search?tbm=vid')
    feature.search('artificial intelligence videos')
    feature.wait_for_results()
    feature.screenshot('result.png')