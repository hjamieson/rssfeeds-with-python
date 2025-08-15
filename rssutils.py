import xml.etree.ElementTree as ET
import requests


def readurl(url):
    """
    given a URL, read the rss feed and parse out the titles.
    args:
        url : https://host/somefeed.xml
    """
    f = requests.get(url)
    # debug the encoding for now:
    encoding = f.apparent_encoding
    print(f"encoding from response={encoding}")

    root = ET.fromstring(f.content.decode(encoding))
    channel = root.find("channel")
    for item in channel.findall("item"):
        title = item.find("title").text
        print(f"100^{title}")
        dc = "http://purl.org/dc/elements/1.1/"
        creator = item.find(f"{{{dc}}}creator").text
        print(f"200^{creator}")
        print(f"300^{item.find('description').text}")


def readfile(path):
    """
    This function reads a static rss.xml file from the local
    filesystem.
    """
    tree = ET.parse(path)
    root = tree.getroot()
    print(root.tag)  # rss
    channel = root.find("channel")
    print(channel.tag)

    for item in channel.findall("item"):
        title = item.find("title").text
        print(title)


def readhttp():
    """
    This reads an rss file from the network.
    """
    f = requests.get("http://localhost:8081/foxrss.xml")
    text = f.text

    root = ET.fromstring(text)
    channel = root.find("channel")
    for item in channel.findall("item"):
        title = item.find("title").text
        print(title)
