let
  pkgs = import <nixpkgs> { config.android_sdk.accept_license = true; };
  androidComposition = pkgs.androidenv.composeAndroidPackages {
    platformToolsVersion = "34.0.5";
    buildToolsVersions = [ "34.0.0" "33.0.2" ];
    platformVersions = [ "34" "33" ];
    includeEmulator = false;
  };
  androidSdk = androidComposition.androidsdk;
in pkgs.mkShell {
  buildInputs = [
    androidSdk
    pkgs.jdk17
    pkgs.gradle
  ];
  ANDROID_HOME = "${androidSdk}/libexec/android-sdk";
  ANDROID_SDK_ROOT = "${androidSdk}/libexec/android-sdk";
  JAVA_HOME = pkgs.jdk17.home;
}
