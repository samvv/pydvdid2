# Contributing

Thank you for taking your time to contribute to this project.

## Installing an editable version of the package

You can install all necessary dependencies and make the executable `pydvdid2`
available on your `PATH` but issuing the following command:

```sh
pip install -e '.[dev,test]'
```

## Testing

Testing is done using [PyTest][pytest].

```sh
pytest
```

[pytest]: https://docs.pytest.org/

## Running `geniso.py` (advanced)

`geniso.py` creates some random ISOs with their CRC64 checksums so that this
tool can be checked on regressions.

> [!WARNING]
>
> This tool should not be run during normal development. There are already some
> test ISOs in place with a (presumably) right CRC64.

Run `./geniso.py --help` to list the options the tool accepts.

Required packages:

 - [**dvdid**][dvdid] for generating the reference CRC64 hashes
 - **7zip**: to extract the ISO so that `dvdid` can read it

[dvdid]: https://github.com/samvv/dvdid

