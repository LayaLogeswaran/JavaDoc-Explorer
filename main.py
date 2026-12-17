from scraper import search_package, search_class

search_topic = input("Enter a Java package or class name: ").strip()

result = search_package(search_topic)

if result is None:
    result = search_class(search_topic)

if result:

    print("\n", result["type"], ":", result["name"])
    print("PACKAGE:", result["package"])

    print("\nEXPLANATION:")
    print(result["explanation"])

    print("\nDOCUMENTATION:", result["url"])

else:
    print("\nPackage or class not found.")

