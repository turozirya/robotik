def run_tests(tests):
    error_count = 0
    passed = 0
    failed = []
    errors = []

    for test in tests:
        try:
            test()
        except AssertionError as e:
            failed.append((test.__name__, str(e)))
            print(f"[KALDI] {test.__name__}")
         
        except Exception as e:
            error_count += 1
            errors.append((test.__name__, str(e)))
            print(f"[HATA] -{type(e).__name__}-{str(e)} - {test.__name__}")

        else:
            passed += 1
            print(f"[GECTI] {test.__name__}")

    print()
    print("=" * 50)
    print("TEST RAPORU")
    print("=" * 50)
    print(f"Toplam : {len(tests)}")
    print(f"Gecen  : {passed}")
    print(f"Kalan  : {len(failed)}")
    print(f"Hata   : {error_count}")

    if failed:
        print()
        print("Kalan testler:")
        for name, message in failed:
            print(f"  - {name}: {message or '(mesaj yok)'}")