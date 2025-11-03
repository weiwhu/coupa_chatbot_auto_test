#!/bin/bash
CUR_DIR=$(dirname "$(realpath "$0")")
cd "$CUR_DIR" || exit

if [ $# -lt 1 ]; then
  echo "need1 args: version"
  echo "e.g.:  run_test.sh test"
  exit 1
fi

VERSION=$1

# clear results dir
rm -f ./results/*.*


if [ ! -f "./setting/set_$VERSION.py" ]; then
  echo "WARNING: NOT find ./setting/set_VERSION.py "
  echo "WARNING: use the default settings.py "

else
  export QTAF_SETTINGS_MODULE="setting.set_$VERSION"
  echo "DONE: QTAF_SETTINGS_MODULE use $QTAF_SETTINGS_MODULE"
fi


# run with multi-thread， which speedup to 30%
# todo:run with sequential execute_type？
#{
#    "tests": ["zoo.test.HelloTest1", "zoo.test.HelloTest2", "zoo.test.HelloTest3"],
#    "execute_type": "sequential"
#}
python3 manage.py runtest --config-file ./testplan/conf_api_"$VERSION"_multi.json


# collect results & send email
REPORT_TO="wei.hu@thoughtworks.com"

python3 reporter.py -v "$VERSION" -t "$REPORT_TO" -p "./results/TestReport.xml"