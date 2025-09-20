from django.test import TestCase


# Create your tests here.
def find_el(page, el, timeout=10000):
    try:
        # 等待元素出现到dom中
        element = page.wait_for_selector(el, state="attached", timeout=timeout)
        # 等待元素可见
        element.wait_for_element_state("visible", timeout=timeout)
        return element
    except Exception as e:
        pass
        return None
