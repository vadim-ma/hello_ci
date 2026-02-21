#!/usr/bin/env python3
"""Hello module"""
import argparse


def hello(mode=None):
    """Transform greeting message based on passed mode"""
    s = "Hello world!"
    if mode == "upper":
        s = s.upper()
    elif mode == "lower":
        s = s.lower()
    elif mode == "title":
        s = s.title()

    return s


def main():
    """Parse arguments and print hello"""
    p = argparse.ArgumentParser()
    p.add_argument("--mode")
    args = p.parse_args()

    print(hello(args.mode))


if __name__ == "__main__":
    main()
