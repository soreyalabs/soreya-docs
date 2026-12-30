# Rent a GPU

You need [credit](credits.md) and an SSH key. Rentals aren't offered [everywhere](../reference/limits.md#places).

## 1. Have an SSH key

If you don't have one, make it on your own computer. Only the `.pub` half is ever shared.

```bash
ssh-keygen -t ed25519
```

## 2. Start a machine

1. Open [GPU Cloud](https://soreya.run/compute) and pick a template: PyTorch, ComfyUI, AI video, Blender or model training.
2. Pick a GPU. The price shown includes disks and SOREYA's 25% markup.
3. Choose the longest time you may need. That amount is reserved, and you pay only for the seconds used.
4. Paste your **public** key and choose **Start machine**.

Leave web access off unless you need Jupyter or ComfyUI in a browser. It opens an address anyone can reach, protected by a long random log-in.

## 3. Work

When the machine is ready, the page shows the SSH command. The meter starts then, not while it is loading. You sign in as `renter`, without root or `sudo`.

**Work in `/workspace`.** Only that folder survives a pause.

Copy results to your own computer with the address and port shown on the page:

```bash
scp -P <port> renter@<address>:/workspace/result.zip .
```

## 4. Stop paying

| Choice | Files | Cost |
|---|---|---|
| Pause | `/workspace` is kept | Storage only |
| Delete | Everything is erased | Nothing |

A machine is deleted when its reserved time ends, and when it stays paused too long. **Copy your files out first.** Nobody can recover them afterwards.

## If it doesn't start

GPUs come and go at the provider. If none can start, or SSH never answers, the machine is deleted and the reservation returns in full. Try another GPU.


---

Previous: [Add and refund credit](credits.md) · [Contents](../README.md) · Next: [Architecture](../architecture/overview.md)
