import sys
import rssutils

if __name__ == "__main__":
    if len(sys.argv) > 1:
        location = sys.argv[1]
        # attempt to determine if this is a file or a url:
        if location.startswith("http"):
            rssutils.readurl(location)
        else:
            rssutils.readfile(location)

    else:
        print("no location given")
